# delivery-pilot-template

> https://rifaterdemsahin.github.io/delivery-pilot-template/index.html

## 🎯 Goal

Delivery Pilot is the toolkit you use to:

- 🏗️ **Build** projects: define what the project should do, then build it.
- 🩹 **Fix** them: errors are logged, fixed and turned into lessons.
- 🔄 **Change and adapt** when requirements change: update the stage that changed, and the work flows down to specs, code and tests.
- 🧭 **Keep it simple** to understand and iterate on: every decision is written down in the stage it belongs to, so anyone (human or LLM) can pick up where the last person stopped.

The template is the **workshop, not the product**. Your project's pages stay front and centre, and the Delivery Pilot tools stay behind the debug button (bottom-right).

### 🧱 Template vs Project: who does what

| | 🧱 **Template** (this repo) | 🏗️ **Project** (made from it) |
|---|---|---|
| **Purpose** | Fixing and scaffolding | Starting and running the build |
| **What it holds** | The 7-stage structure, specs, debug panel, skills, smoke tests | The product's own pages, data and decisions |
| **Where it shows** | Only behind the Delivery Pilot button (bottom-right): stage notes, carousel, master review, specs, logs | The top menu and the pages people use |
| **How it changes** | Updated in the background to support **spec-driven development** | Iterates on the product, and takes template updates when they land |

- **Template pages are reachable only from the Delivery Pilot panel**, which has its own logo. The top menu belongs to the project; the scaffolding never competes with it.
- **Improvements flow both ways.** When a project builds something every project needs (a shared top menu, a question-and-answer loop, a before-and-after page), it is ported back here; template updates are then pulled into each project.
- **Errors and fixes are logged to `6_Semblance/`, environment values to `2_Environment/`**, so any project can be investigated, fixed and evolved from the debug panel.

**Backport candidates from projects** (to review): a shared, logically grouped top menu with a highlighted current section; a Questions page with a copy-answers button and an unanswered-only filter; an Answers page that records each round and what changed; a Before & After page.

### 🧭 The Delivery Pilot Button

<img src="3_Simulation/deliverypilot_logo_256.webp" alt="Delivery Pilot logo" width="96" align="right">

Every page shows the Delivery Pilot logo as a round button in the bottom-right corner. Click it to open the Delivery Pilot panel:

- 📝 **Quick stage note:** pick a stage (Real objectives, Environment updates, …), type the note and save it to the project's Azure storage (see [Stage Notes](#-stage-notes--give-feedback-build-in-bulk)).
- 🛫 **Delivery Pilot Framework:** the 7 stages and the simulation carousel.
- 🗂️ **Pages:** every stage document and tool (specs, logs, knowledge graph, master review, all notes), with search.

The button image is a compressed copy of [`3_Simulation/deliverypilot_logo.jpeg`](3_Simulation/deliverypilot_logo.jpeg): `deliverypilot_logo_96.webp` (5 KB) and `deliverypilot_logo_256.webp` (24 KB, for high-DPI screens).

A template for **self-learning projects using AI agents**. This project provides a structured 7-stage framework with 7 dedicated agents that guide the journey from problem definition to validated deployment — with each agent owning its stage and communicating through a shared thinking log.

## Agentic Workflow

```mermaid
graph TD
    USER["User Task"]
    RA["Real Agent<br/>1_Real_Unknown<br/>Coordinator: OKRs, tasks, risks"]
    EA["Environment Agent<br/>2_Environment<br/>Blueprints, tools, deps, costs, context"]
    SA["Simulation Agent<br/>3_Simulation<br/>Visual designs, mockups, versions"]
    FA["Formula Agent<br/>4_Formula<br/>Specs, approval gate"]
    SYA["Symbols Agent<br/>5_Symbols<br/>Code implementation"]
    TA["Test Agent<br/>7_Testing_Known<br/>Smoke tests, code reviews"]
    SEA["Semblance Agent<br/>6_Semblance<br/>Error fixes, lessons, sub-agents"]
    LOG["llm_thinking_log.md<br/>Agent Communication Hub"]

    USER --> RA
    RA -->|dispatches| EA
    EA -->|blueprints| SA
    SA -->|designs| FA
    FA -->|specs + approval| SYA
    SYA -->|code| TA
    TA -->|errors found| SEA
    SEA -->|lessons + fixes| RA
    RA --> LOG
    EA --> LOG
    SA --> LOG
    FA --> LOG
    SYA --> LOG
    TA --> LOG
    SEA --> LOG

    style RA fill:#8b5cf6,color:#fff
    style EA fill:#06b6d4,color:#fff
    style SA fill:#10b981,color:#fff
    style FA fill:#f59e0b,color:#fff
    style SYA fill:#ef4444,color:#fff
    style TA fill:#3b82f6,color:#fff
    style SEA fill:#ec4899,color:#fff
    style LOG fill:#1e293b,color:#94a3b8
```

**How the agents communicate**: All 7 agents write their reasoning to `4_Formula/llm_thinking_log.md`. Upstream agents log their decisions; downstream agents read those logs before acting. The Semblance Agent closes the loop by feeding resolved errors and lessons back to the Real Agent.

---

## Why Use This Template? — Self-Learning Through Agentic Feedback

This template is designed as a **self-learning platform** — every project built with it becomes smarter over time. The 7-stage structure with 7 dedicated agents creates closed-loop learning:

| Agent | Learning Mechanism |
|-------|-------------------|
| **Real Agent** | Evolves responsibility — scans the status quo, updates `risks.md` with new risks, applies mitigations |
| **Environment Agent** | Compares models/tools, tracks costs, suggests optimizations — recorded in `costs.md` |
| **Simulation Agent** | Creates versioned designs — every iteration is preserved for comparison |
| **Formula Agent** | Specs are versioned and checked against incoming tasks — warns when behavior conflicts |
| **Symbols Agent** | Coding rules in `5_Symbols/rules/` enforce consistency — lessons become standards |
| **Test Agent + Semblance Agent** | **Sub-synthesis loop**: Test finds errors → Semblance fixes + analyzes → creates sub-agents to mitigate root causes → lessons fed back to Real Agent |

**The feedback loop**: Every error found in `7_Testing_Known` flows through `6_Semblance/` (as documented fixes and lessons), then back to the Real Agent. The Real Agent uses this to update `risks.md` and adjust task priorities. Over time, the project learns from every mistake — each resolved error makes the system stronger.

---

## 🧠 Cognitive Mapping — 7 Stages to Self-Learning

The framework mimics how humans learn: recognize ignorance, build context, visualize, synthesize, execute, get feedback, and consolidate.

| Stage | Folder | Cognitive Step | Agent |
|-------|--------|---------------|-------|
| 1 | `1_Real_Unknown` | **Active Ignorance** — State what you don't know | Real Agent |
| 2 | `2_Environment` | **Mental Sandbox** — Build context and constraints | Environment Agent |
| 3 | `3_Simulation` | **Visualization** — Make the invisible visible | Simulation Agent |
| 4 | `4_Formula` | **Synthesis** — Plan, spec, and decide | Formula Agent |
| 5 | `5_Symbols` | **Execution** — Turn plans into reality | Symbols Agent |
| 7 | `7_Testing_Known` | **Validation** — Prove it works | Test Agent |
| 6 | `6_Semblance` | **Feedback Loop** — Learn from errors, improve | Semblance Agent |

---

## How to use

1. Fork or clone this repo
2. Read `agents.md` for agent coordination rules
3. Read `1_Real_Unknown/What/prompts.md` for the prompt history and PM framework
4. Start with `1_Real_Unknown/` — define your problem (`Why/`) and OKRs/Tasks (`What/`)
5. Customize the **project menu** in `navigation_config.json` with your project's application pages (not framework internals)
6. Update `calendar_config.json` with your project's milestones and deadlines
7. Let AI agents guide you through each stage

## Product Rules (All Forks Must Follow)

### 1. 🎯 Emojis Required on All Menu Items

Every menu label (both top menu and debug menu) must have a relevant leading emoji. This makes navigation more visual and easier to scan.

### 2. 🎯 Project Menu = OKRs & Outcomes

The **project menu** (always visible top menu) must surface your project's Objectives and Key Results (OKRs) and outcomes — NOT template plumbing. When users land on your live site, they should immediately see:
- What you're trying to achieve (OKRs)
- Progress tracking (Dashboard, Kanban)
- Timeline (Calendar)
- Project-specific features

**Do NOT put** delivery-pilot stage folders (1_Real_Unknown, 2_Environment, etc.) or template infrastructure in the project menu. Those belong in the Debug Menu.

### 3. 🔧 Template Infrastructure is Background

The delivery-pilot template (debug menu, delivery-template chrome, toolbox/nav sync internals) stays available but secondary. Keep debug/delivery-template items in a secondary/background area:
- Footer link
- Collapsed Debug section
- Clearly labeled secondary menu (bottom-right debug button)

The primary focus when live: **showing that the project is reaching its OKRs**.

### 4. 📅 Calendar View for Schedules

This template includes a **reusable calendar view component** (`5_Symbols/calendar_view.html`) with month/week visual digest. Projects should:
- Edit `calendar_config.json` to add their milestones, deadlines, reviews, and deploys
- Include the calendar in their project menu for easy timeline visibility
- Use calendar types: milestone, deadline, review, deploy

## Links

- **GitHub Pages:** [https://rifaterdemsahin.github.io/delivery-pilot-template/](https://rifaterdemsahin.github.io/delivery-pilot-template/)
- **Artifacts Carousel:** [5_Symbols/deliverypilot/artifacts_carousel.html](5_Symbols/deliverypilot/artifacts_carousel.html)
- **GitHub:** [delivery-pilot-template](https://github.com/rifaterdemsahin/delivery-pilot-template)
- **LinkedIn:** [rifaterdemsahin](https://www.linkedin.com/in/rifaterdemsahin/)
- **YouTube:** [@RifatErdemSahin](https://www.youtube.com/@RifatErdemSahin)

> Example of a live Pages site: [https://rifaterdemsahin.github.io/proxmox/](https://rifaterdemsahin.github.io/proxmox/)

## 📝 Stage Notes — Give Feedback, Build in Bulk

Every project built from the template gets its own notes store in Azure (`dpcflogpush/dp-<repo-name>/stage_notes.json`, RULE-004). Leave a note against a stage, for example *"Real → Objectives: target 500 users by March"* or *"Environment → Infrastructure: move the DB to Fly.io"*. An agent later picks up all open notes and builds them in one pass.

```bash
python3 5_Symbols/toolbox/stage_notes.py serve        # open http://localhost:30300/5_Symbols/deliverypilot/stage_notes.html
python3 5_Symbols/toolbox/stage_notes.py add 2_Environment "Add Redis cache" --topic Infrastructure
python3 5_Symbols/toolbox/stage_notes.py pull         # open notes -> 1_Real_Unknown/What/stage_notes_inbox.md
python3 5_Symbols/toolbox/stage_notes.py prompt       # bulk-build prompt to paste into an agent
python3 5_Symbols/toolbox/stage_notes.py applied <id> --commit <sha>
```

- The page is also in the debug menu (📝 Stage Notes). On GitHub Pages there is no server, so notes stay in your browser. Run `serve` later and click **Push local notes to Azure**.
- Azure is reached through your Azure CLI sign-in, so no key is stored in the repo or sent to the browser. Set `auth_mode` in `2_Environment/platform_config.json`: `key` (the CLI looks up the account key) or `login` (needs the *Storage Blob Data Contributor* role).

---

## Refactor

Copy-paste this prompt into an agent working in an **existing** repo. It must follow the template standing orders (`5_Symbols/rules/agent_operating_rules.md`).

```
Refactor this existing project onto the delivery-pilot-template:
https://github.com/rifaterdemsahin/delivery-pilot-template

Read first: agents.md and 5_Symbols/rules/agent_operating_rules.md (RULE-001 through RULE-005).

Purpose — Delivery Pilot is the workshop, not the product. Use it to define the
project (1_Real_Unknown, 2_Environment), build it (3_Simulation → 4_Formula → 5_Symbols)
and fix it when needed (7_Testing_Known → 6_Semblance). The project itself stays front and centre.

PRESERVE PROJECT PAGES (do this first, never skip):
- Inventory every existing user-facing page, route, asset and its URL before moving anything.
- Move application code into 5_Symbols/project/ with git mv (keeps history). Never delete or rewrite product pages to fit the template.
- Keep public URLs working: if a page moves, update links and leave a redirect stub at the old path.
- The root index.html shows the PROJECT (its hero, features, status). If the project already has an
  index.html, keep its content and only add the floating debug button + debug overlay (SPEC-029).
- projectMenu in navigation_config.json lists only the project's pages, each with a leading emoji.
- All Delivery Pilot material (7 stages, specs, logs, tools) lives behind the bottom-right debug button.
- That button is the Delivery Pilot logo (copy 3_Simulation/deliverypilot_logo_96.webp + _256.webp); clicking it
  shows the quick stage note, the framework panel and the page links (SPEC-031).
- After the refactor, open every original page and confirm it still renders (smoke_test.py + Chrome).

RULE-001 — After each change, formulate what you did as a spec in 4_Formula/specs.md. Log reasoning in 4_Formula/llm_thinking_log.md.
RULE-002 — After every logical change, commit and push. Do not batch unrelated work. Never commit secrets.
RULE-003 — Default deployment with no state systems is Cloudflare Workers; when there are many HTML files and state getting saved, use Fly.io to manage packing and deployments. Both take credentials from Azure Key Vault. Static frontends stay on GitHub Pages.
RULE-004 — Default storage is Azure project-based storage with an isolated project container (e.g. dp-<project-name>). Do not default to Fly volumes, R2, or git LFS.
RULE-005 — Allowed root folders only:
  .claude/skills
  .github/workflows
  .kilo/skills
  1_Real_Unknown
  2_Environment
  3_Simulation
  4_Formula
  5_Symbols
  6_Semblance
  7_Testing_Known
Move every other root file or folder into the related subfolder of those (git mv, then fix references).
Keep at repo root only: index.html, _README.md (symlink README.md -> _README.md), robots.txt, sitemap.xml, .gitignore, .env.example, navigation_config.json, agents.md.

Stage Architecture & Placement:
- 1_Real_Unknown/: Group into Golden Circle subfolders:
  - Why/ (problem_statement.md, requirements.md, hypotheses.md, questions.md)
  - How/ (kanban.md, costs.md, risks.md, sanity_check_report.md, mindmap.md, patterns.md, ai_harness.md)
  - What/ (okrs.md, tasks.md, todos.md, prompts.md)
  All subfolders and stage roots use _README.md (SPEC-018).
- 5_Symbols/: Partition cleanly into:
  - project/ — Application & consumer-specific source code
  - deliverypilot/ — Framework tools (markdown_renderer.html, artifacts_carousel.html, master_review/)
  - rules/ — Agent operating rules and coding standards
  - toolbox/ — Automation scripts (nav_sync.py, gen_repo_files.py, smoke_test.py, harness_packet.py)
- Navigation Purity (SPEC-021):
  - projectMenu in navigation_config.json contains ONLY user application pages (e.g. index.html).
  - Delivery Pilot framework pages and 7-stage docs remain strictly behind the floating debug icon (debugMenu).

Replace template placeholders. Map existing files into those folders. Fix broken links.

Stage notes (SPEC-030) — feedback goes in, built in bulk:
- Keep 5_Symbols/toolbox/stage_notes.py and 5_Symbols/deliverypilot/stage_notes.html.
- Set "stage_notes" in 2_Environment/platform_config.json (account dpcflogpush; container dp-<repo-name>).
- To build feedback: stage_notes.py pull → apply each note in its stage folder, upstream first
  (Real objectives → Environment updates → Simulation → Formula → Symbols → Testing) → commit + push →
  stage_notes.py applied <ids> --commit <sha>.

Secrets: use this Key Vault and do NOT create a new one:
  /vaults/dp-kv-deliverypilot/secrets
Save and load all credentials there (Fly.io, Cloudflare Workers, Azure Storage, APIs).

Pull needed skills from popular GitHub skill repos. Place Claude skills in .claude/skills, Kilo skills in .kilo/skills, workflows in .github/workflows.

Bot-driven work uses the AI harness (SPEC-014/SPEC-015/SPEC-019, runbook 4_Formula/harness.md): one task packet in 1_Real_Unknown/What/tasks.md (id, outcome, allowed/forbidden paths, verifier) → validate with 5_Symbols/toolbox/harness_packet.py → branch bot/<id> → implement → smoke_test.py green → one PR, human merges. Bot PRs are CI-guarded (.github/workflows/harness.yml).

Per-bot specs: copy 4_Formula/bot_spec.md to 4_Formula/bot_spec_<agent>.md and fill in that bot's values.

Verification Pipeline:
  python3 5_Symbols/toolbox/nav_sync.py
  python3 5_Symbols/toolbox/gen_repo_files.py
  python3 5_Symbols/toolbox/smoke_test.py
Commit and push each logical step (RULE-002).
```

## Init

Copy-paste this prompt to **start** a project from the template. Fill in the goal lines.

```
Init this project from the delivery-pilot-template:
https://github.com/rifaterdemsahin/delivery-pilot-template

Read first: agents.md and 5_Symbols/rules/agent_operating_rules.md (RULE-001 through RULE-005).

RULE-001 — Formulate what you did as a spec in 4_Formula/specs.md. Log reasoning in 4_Formula/llm_thinking_log.md.
RULE-002 — After every logical change, commit and push. Never commit secrets.
RULE-003 — Default deployment with no state is Cloudflare Workers; when many HTML files and state getting saved, use Fly.io to manage packing and deployments. Credentials from Azure Key Vault.
RULE-004 — Default storage is Azure project-based storage (isolated project container dp-<project-name>).
RULE-005 — Allowed root folders only: .claude/skills, .github/workflows, .kilo/skills, 1_Real_Unknown … 7_Testing_Known. Move extras into those. Keep index.html, _README.md, robots.txt, sitemap.xml, navigation_config.json, agents.md at the repo root.

Stage Structure:
- 1_Real_Unknown/: Golden Circle Why/, How/, What/ subfolders with _README.md.
- 5_Symbols/: Partition into project/ (application code) and deliverypilot/ (framework tools).
- Navigation: Keep delivery pilot behind debug icon only; projectMenu for application pages.
- index.html shows the project, not the framework (SPEC-029). Project pages live in 5_Symbols/project/.
- Bottom-right button = Delivery Pilot logo (3_Simulation/deliverypilot_logo_96.webp); it opens the quick stage note + framework pages (SPEC-031).
- Stage notes (SPEC-030): set "stage_notes" in 2_Environment/platform_config.json; feedback is added with
  stage_notes.py (or the 📝 Stage Notes page) and built in bulk via stage_notes.py pull / applied.

Replace placeholders. Create the 7-stage folders. Commit and push each step.

Secrets: use this Key Vault and do NOT create a new one:
  /vaults/dp-kv-deliverypilot/secrets

Goal of this project:
  objective is ...
  key result is ...
  environment is ...
  sources are ...

Pull needed skills from popular GitHub skill repos into .claude/skills and .kilo/skills.

Bot-driven work uses the AI harness (SPEC-014/SPEC-015/SPEC-019, runbook 4_Formula/harness.md): task packets in 1_Real_Unknown/What/tasks.md → validate with 5_Symbols/toolbox/harness_packet.py → branch bot/<id> → smoke_test.py green → one PR per task, human merges.

Per-bot specs: copy 4_Formula/bot_spec.md to 4_Formula/bot_spec_<agent>.md per agent and fill in its values.

Verification Pipeline:
  python3 5_Symbols/toolbox/nav_sync.py
  python3 5_Symbols/toolbox/gen_repo_files.py
  python3 5_Symbols/toolbox/smoke_test.py
```
