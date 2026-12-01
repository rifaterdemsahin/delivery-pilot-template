#!/usr/bin/env python3
"""Project-scoped stage notes stored in Azure Blob Storage (SPEC-030).

You leave short notes against a stage ("Real: objective X changed",
"Environment: move DB to Fly.io"), they land in the project's own Azure
container, and an agent later pulls them and builds them in bulk.

Storage: <account>/<container>/stage_notes.json, where account and container
come from the "stage_notes" block of 2_Environment/platform_config.json
(container defaults to dp-<repo-name>, RULE-004). Azure is reached through the
Azure CLI, so no key is ever stored in the repo or sent to the browser.
Auth mode: "login" (needs Storage Blob Data Contributor) or "key" (the CLI
looks the account key up at runtime) — set DP_NOTES_AUTH to override.
If Azure is unreachable, notes fall back to ~/.cache/delivery-pilot/<container>.json.

Usage:
  stage_notes.py serve [--port 30300]   serve the repo + notes API on 127.0.0.1, then open
                                        /5_Symbols/deliverypilot/stage_notes.html
  stage_notes.py list [--all]           print open (or all) notes
  stage_notes.py add STAGE TEXT [--topic T]
  stage_notes.py pull                   write open notes to 1_Real_Unknown/What/stage_notes_inbox.md
  stage_notes.py applied ID [ID ...] [--commit SHA]   mark notes as built
  stage_notes.py prompt                 print the bulk-build prompt for an agent
Standard library only.
"""
import argparse
import datetime as dt
import functools
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import uuid

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONFIG_PATH = os.path.join(ROOT, "2_Environment", "platform_config.json")
INBOX_PATH = os.path.join(ROOT, "1_Real_Unknown", "What", "stage_notes_inbox.md")
BLOB_NAME = "stage_notes.json"

STAGES = {
    "1_Real_Unknown": "🎯 Real — objectives, OKRs, tasks, risks",
    "2_Environment": "🌍 Environment — tools, infrastructure, dependencies, costs",
    "3_Simulation": "🎨 Simulation — designs, mockups, flows",
    "4_Formula": "📐 Formula — specs, decisions, plans",
    "5_Symbols": "💻 Symbols — code and naming",
    "6_Semblance": "🩹 Semblance — errors, fixes, lessons",
    "7_Testing_Known": "✅ Testing — tests and validation",
}
STATUSES = ("open", "applied")
_lock = threading.Lock()


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def repo_name():
    try:
        url = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"],
                             capture_output=True, text=True, check=True).stdout.strip()
        return re.sub(r"\.git$", "", url.rstrip("/").split("/")[-1].split(":")[-1])
    except (subprocess.CalledProcessError, FileNotFoundError):
        return os.path.basename(ROOT)


def settings():
    cfg = {}
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            cfg = json.load(f).get("stage_notes", {})
    project = repo_name()
    container = cfg.get("container") or "dp-" + project
    container = re.sub(r"[^a-z0-9-]", "-", container.lower())[:63]
    return {
        "project": project,
        "account": cfg.get("account", "dpcflogpush"),
        "container": container,
        "auth": os.environ.get("DP_NOTES_AUTH", cfg.get("auth_mode", "login")),
    }


class Store:
    """Read-modify-write of one JSON blob, guarded by ETag; local fallback on failure."""

    def __init__(self):
        self.s = settings()
        self.cache = os.path.join(os.path.expanduser("~/.cache/delivery-pilot"), self.s["container"] + ".json")
        self.mode = "azure"
        self.error = ""

    def _az(self, *args):
        cmd = ["az", "storage", *args, "--account-name", self.s["account"],
               "--auth-mode", self.s["auth"], "--only-show-errors", "-o", "json"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout).strip() else "az failed")
        return json.loads(r.stdout) if r.stdout.strip() else None

    def _empty(self):
        return {"project": self.s["project"], "container": self.s["container"], "updated": now(), "notes": []}

    def _read_azure(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, BLOB_NAME)
            try:
                props = self._az("blob", "download", "-c", self.s["container"], "-n", BLOB_NAME, "-f", path)
            except RuntimeError as e:
                if "BlobNotFound" in str(e) or "ContainerNotFound" in str(e) or "does not exist" in str(e):
                    return self._empty(), None
                raise
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            return data, (props or {}).get("properties", {}).get("etag") or (props or {}).get("etag")

    def _write_azure(self, data, etag):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, BLOB_NAME)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            args = ["blob", "upload", "-c", self.s["container"], "-n", BLOB_NAME, "-f", path,
                    "--overwrite", "--content-type", "application/json"]
            args += ["--if-match", etag] if etag else ["--if-none-match", "*"]
            try:
                self._az(*args)
            except RuntimeError as e:
                if "ContainerNotFound" in str(e):
                    self._az("container", "create", "-n", self.s["container"])
                    self._az(*args)
                else:
                    raise

    def _read_local(self):
        if os.path.exists(self.cache):
            with open(self.cache, encoding="utf-8") as f:
                return json.load(f)
        return self._empty()

    def _write_local(self, data):
        os.makedirs(os.path.dirname(self.cache), exist_ok=True)
        with open(self.cache, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def load(self):
        try:
            data, _ = self._read_azure()
            self.mode, self.error = "azure", ""
            return data
        except RuntimeError as e:
            self.mode, self.error = "local", str(e)
            return self._read_local()

    def mutate(self, fn):
        """Apply fn(data) and save. Retries on ETag conflict; falls back to local cache."""
        with _lock:
            for _ in range(3):
                try:
                    data, etag = self._read_azure()
                    result = fn(data)
                    data["updated"] = now()
                    self._write_azure(data, etag)
                    self.mode, self.error = "azure", ""
                    return result
                except RuntimeError as e:
                    if "ConditionNotMet" in str(e) or "BlobAlreadyExists" in str(e):
                        continue
                    self.mode, self.error = "local", str(e)
                    break
            data = self._read_local()
            result = fn(data)
            data["updated"] = now()
            self._write_local(data)
            return result


def add_note(store, stage, text, topic="", author=""):
    if stage not in STAGES:
        raise ValueError("unknown stage: " + stage)
    text = (text or "").strip()
    if not text:
        raise ValueError("empty note")
    note = {"id": uuid.uuid4().hex[:8], "stage": stage, "topic": (topic or "").strip()[:80],
            "text": text[:4000], "author": (author or "").strip()[:80],
            "status": "open", "created": now()}
    store.mutate(lambda d: d["notes"].append(note))
    return note


def set_status(store, ids, status, commit=""):
    if status not in STATUSES:
        raise ValueError("bad status")
    ids = set(ids)

    def fn(d):
        hit = 0
        for n in d["notes"]:
            if n["id"] in ids:
                n["status"] = status
                n["applied_at"] = now() if status == "applied" else None
                if commit:
                    n["applied_commit"] = commit
                hit += 1
        return hit
    return store.mutate(fn)


def delete_note(store, note_id):
    def fn(d):
        before = len(d["notes"])
        d["notes"] = [n for n in d["notes"] if n["id"] != note_id]
        return before - len(d["notes"])
    return store.mutate(fn)


def bulk_prompt(s):
    return f"""Build the open stage notes for this project in bulk (SPEC-030).

1. Run: python3 5_Symbols/toolbox/stage_notes.py pull
2. Read 1_Real_Unknown/What/stage_notes_inbox.md. Each note names its stage folder.
3. Apply each note in its stage, upstream first (1_Real_Unknown → 2_Environment → 3_Simulation → 4_Formula → 5_Symbols → 7_Testing_Known → 6_Semblance):
   - 1_Real_Unknown: update Why/ + What/okrs.md, What/tasks.md, How/risks.md
   - 2_Environment: update the matching setup/tool doc and architecture.md
   - later stages: follow agents.md (spec in 4_Formula/specs.md before code in 5_Symbols)
4. Preserve project pages: do not remove or overwrite 5_Symbols/project/, projectMenu entries or the product content of index.html.
5. After each logical change: commit and push (RULE-002), then mark the built notes:
   python3 5_Symbols/toolbox/stage_notes.py applied <id> [<id> ...] --commit <sha>
6. Ask me before acting on a note that is ambiguous or conflicts with an active spec.

Notes live in Azure: {s['account']}/{s['container']}/{BLOB_NAME}
"""


def write_inbox(data, s):
    open_notes = [n for n in data["notes"] if n.get("status") == "open"]
    lines = ["# 📥 Stage Notes Inbox", "",
             f"> Pulled {now()} from Azure `{s['account']}/{s['container']}/{BLOB_NAME}` by `5_Symbols/toolbox/stage_notes.py pull`.",
             "> Agents build these in bulk, then mark them with `stage_notes.py applied <id>`.",
             "> Related: [[../../4_Formula/specs.md|specified by]] (SPEC-030) · [[tasks.md|feeds]] · [[okrs.md|updates]]", "",
             f"**Open notes:** {len(open_notes)}", ""]
    for stage, label in STAGES.items():
        items = [n for n in open_notes if n["stage"] == stage]
        if not items:
            continue
        lines += [f"## {label}", f"`{stage}/`", ""]
        for n in sorted(items, key=lambda x: x["created"]):
            topic = f" **{n['topic']}** —" if n.get("topic") else ""
            text = n["text"].replace("\n", "\n  ")
            lines.append(f"- [ ] `{n['id']}`{topic} {text}  _({n['created'][:10]})_")
        lines.append("")
    if not open_notes:
        lines.append("_No open notes._")
    with open(INBOX_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return len(open_notes)


class Handler(http.server.SimpleHTTPRequestHandler):
    store = None

    def log_message(self, fmt, *args):
        if "/api/" in (args[0] if args else ""):
            sys.stderr.write("%s\n" % (fmt % args))

    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _meta(self):
        s = self.store.s
        return {"storage": self.store.mode, "error": self.store.error, "project": s["project"],
                "account": s["account"], "container": s["container"]}

    def do_GET(self):
        if self.path.split("?")[0] == "/api/notes":
            data = self.store.load()
            return self._json(200, {"ok": True, **self._meta(), "notes": data["notes"],
                                    "stages": STAGES, "prompt": bulk_prompt(self.store.s)})
        return super().do_GET()

    def do_POST(self):
        path = self.path.split("?")[0]
        if not path.startswith("/api/notes"):
            return self._json(404, {"ok": False, "error": "not found"})
        # Same-origin only: reject cross-site writes from other pages in the browser.
        origin = self.headers.get("Origin")
        if origin and origin != f"http://{self.headers.get('Host')}":
            return self._json(403, {"ok": False, "error": "cross-origin request refused"})
        try:
            length = min(int(self.headers.get("Content-Length") or 0), 64 * 1024)
            body = json.loads(self.rfile.read(length) or b"{}")
            if path == "/api/notes":
                notes = body.get("notes") if isinstance(body.get("notes"), list) else [body]
                added = [add_note(self.store, n.get("stage"), n.get("text"), n.get("topic"), n.get("author"))
                         for n in notes[:200]]
                return self._json(200, {"ok": True, **self._meta(), "added": added})
            if path == "/api/notes/status":
                hit = set_status(self.store, [body.get("id")], body.get("status"))
                return self._json(200, {"ok": bool(hit), **self._meta()})
            if path == "/api/notes/delete":
                hit = delete_note(self.store, body.get("id"))
                return self._json(200, {"ok": bool(hit), **self._meta()})
            return self._json(404, {"ok": False, "error": "not found"})
        except (ValueError, TypeError, json.JSONDecodeError) as e:
            return self._json(400, {"ok": False, "error": str(e)})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("serve"); sp.add_argument("--port", type=int, default=30300)
    sl = sub.add_parser("list"); sl.add_argument("--all", action="store_true")
    sa = sub.add_parser("add"); sa.add_argument("stage", choices=list(STAGES)); sa.add_argument("text"); sa.add_argument("--topic", default="")
    sub.add_parser("pull")
    sd = sub.add_parser("applied"); sd.add_argument("ids", nargs="+"); sd.add_argument("--commit", default="")
    sub.add_parser("prompt")
    a = ap.parse_args()

    store = Store()
    s = store.s
    if a.cmd == "serve":
        Handler.store = store
        handler = functools.partial(Handler, directory=ROOT)
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.port), handler)
        print(f"📝 Stage notes → Azure {s['account']}/{s['container']}/{BLOB_NAME} (auth: {s['auth']})")
        print(f"   Open http://localhost:{a.port}/5_Symbols/deliverypilot/stage_notes.html")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
        return 0
    if a.cmd == "prompt":
        print(bulk_prompt(s))
        return 0
    if a.cmd == "add":
        n = add_note(store, a.stage, a.text, a.topic)
        print(f"added {n['id']} ({store.mode})")
        return 0
    if a.cmd == "applied":
        hit = set_status(store, a.ids, "applied", a.commit)
        print(f"marked {hit} note(s) applied ({store.mode})")
        return 0 if hit else 1
    data = store.load()
    if store.mode != "azure":
        print(f"⚠️  Azure unavailable, using local cache {store.cache}: {store.error}", file=sys.stderr)
    if a.cmd == "pull":
        count = write_inbox(data, s)
        print(f"wrote {count} open note(s) to {os.path.relpath(INBOX_PATH, ROOT)}")
        return 0
    for n in data["notes"]:
        if a.all or n["status"] == "open":
            print(f"{n['id']}  [{n['status']}]  {n['stage']}  {n.get('topic') or '-'}: {n['text'][:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
