# Technical Specifications

> **Stage 4: Formula** — Living specs document. All features must be specced here before code touches `5_Symbols`.

## Spec System Rules
1. **Before implementation** — every feature gets a spec entry here
2. **New tasks arriving** — check this file for affected specs, flag changes with `[NEEDS UPDATE]`
3. **Warn on mismatch** — if a task would alter behavior covered by an existing spec, flag and warn before coding
4. **Post-implementation** — update the spec to reflect final decisions
5. **Code drift detection** — After implementation in `5_Symbols`, diff the code against active specs. Flag deviations with `[DRIFT]` and document in `llm_thinking_log.md`
6. **Formulate what you did** — After completing work, always write or update a spec in this file that describes the behavior **as delivered**, then add it to the Formula folder. Standing orders: `5_Symbols/rules/agent_operating_rules.md` (RULE-001). Then commit and push (RULE-002).

---

## Active Specs

### SPEC-001: Two-Menu Navigation Architecture
- **Status:** Active
- **Description:** Project Menu (always visible) + Debug Menu (toggle via bottom-right button, persisted via cookie)
- **Key Behaviors:**
  - **Project Menu** — always visible, shows project-specific links (Home, Docs, API). End-user facing. Every project HTML output must include this menu.
  - **Debug Menu** — hidden by default, toggled via bottom-right debug button. Shows the delivery pilot framework: all 7 stages, agent files, config files. Developer-facing.
  - Both menus read from `navigation_config.json` as a single source of truth
  - Fallback arrays in `index.html` and `5_Symbols/markdown_renderer.html` must stay in sync
  - Search with autocomplete in debug menu
  - `index.html` (root, GitHub Pages entry point) is a **project page** → gets Project Menu + Debug Menu (for developers)
  - `5_Symbols/markdown_renderer.html` renders markdown files → gets both menus so any doc page has full navigation
  - New HTML outputs created by the project should use the shared menu loading code so menus stay consistent
- **Related Files:** `index.html`, `5_Symbols/markdown_renderer.html`, `navigation_config.json`, `4_Formula/navigation.md`
- **Last Updated:** 2026-07-12

### SPEC-002: Markdown Renderer with GitHub Edit
- **Status:** Active
- **Description:** `5_Symbols/markdown_renderer.html` renders any markdown file via URL query parameter, with Edit on GitHub button. Lives in `5_Symbols` (it is source code, not a root entry point); only `index.html` stays at the root for GitHub Pages.
- **Key Behaviors:**
  - Loads markdown from `?file=` query parameter; the parameter is always a **root-relative** path (e.g. `1_Real_Unknown/risks.md`)
  - All internal fetches/links inside the renderer are prefixed with `../` (site root is one level up from the renderer)
  - Renders via marked.js + PrismJS syntax highlighting
  - "Edit on GitHub" button derives `{user}/{repo}` from `location.hostname`/`pathname` on `*.github.io` (template-reusable); falls back to the configured repo when served locally
  - Debug menu toggle available in renderer
- **Related Files:** `5_Symbols/markdown_renderer.html`, `index.html`, `navigation_config.json`
- **Last Updated:** 2026-07-12

### SPEC-003: Image Carousel
- **Status:** Active
- **Description:** Auto-updating image carousel on `index.html` loaded dynamically from `3_Simulation/`
- **Key Behaviors:**
  - Reads image list from `carousel_config.json`
  - Supports `.png`, `.jpg`, `.gif`, `.webp`
  - Manual navigation with prev/next buttons
  - Auto-advance with CSS transitions
- **Related Files:** `index.html`, `3_Simulation/carousel_config.json`
- **Last Updated:** 2026-05-30

### SPEC-004: Secrets Management via Azure Key Vault
- **Status:** Active
- **Description:** All secrets stored in Azure Key Vault, loaded at runtime, never in git
- **Key Behaviors:**
  - `.env.example` lists required variables with empty values
  - Secrets loaded via Azure SDK or GitHub Actions
  - One Key Vault per environment (dev/staging/prod)
  - Supabase keys, Axiom tokens, Fly.io tokens, Cloudflare tokens, and Azure Storage keys all in Key Vault
  - Fly.io and Cloudflare Workers both take credentials from Key Vault (SPEC-012 / RULE-003)
- **Related Files:** `.env.example`, `2_Environment/setup_azure.md`, `5_Symbols/rules/agent_operating_rules.md`
- **Last Updated:** 2026-09-10

### SPEC-005: Specs System (this file)
- **Status:** Active
- **Description:** All features must be specced in `4_Formula/specs.md` before implementation. New tasks check specs, flag updates, warn on conflicts.
- **Key Behaviors:**
  - Spec lives in `4_Formula/specs.md`
  - New tasks check for affected specs
  - `[NEEDS UPDATE]` flag for specs requiring changes
  - Warning emitted when a task contradicts an active spec
  - After delivery, formulate what was done as a spec in this file (RULE-001 / SPEC-011)
- **Related Files:** `4_Formula/specs.md`, `AGENTS.md`, all agent persona files, `5_Symbols/rules/agent_operating_rules.md`
- **Last Updated:** 2026-09-10

### SPEC-006: Stage Dependency Chain (1 → 2 → 3)
- **Status:** Active
- **Description:** Defines how upstream stages feed each other and what each stage contributes to the downstream stages.
- **Key Behaviors:**
  - `1_Real_Unknown` defines the objective: problem statement, OKRs, hypotheses, and open questions. This drives what tools and environment are needed.
  - `2_Environment` defines the tooling: blueprints, architecture (Mermaid/Excalidraw), setup guides, dependencies, libraries, and packages. Changes here determine what is possible in 3_Simulation designs.
  - `3_Simulation` defines the vision: visual designs, mockups, wireframes, flow diagrams. These must reflect both the objectives (from stage 1) and the technical constraints (from stage 2).
  - The chain flows: `1_Real_Unknown` (why) → `2_Environment` (what tools) → `3_Simulation` (visual vision) → `4_Formula` (specs + approval) → `5_Symbols` (code).
  - When a dependency changes in stage 2 (e.g., a new library or tool), stage 3 designs must be reviewed for compatibility and updated if needed.
  - Stage 1 OKR changes ripple through stage 2 (do we need new tools?) and stage 3 (does the design still match the objective?).
- **Related Files:** `1_Real_Unknown/problem_statement.md`, `1_Real_Unknown/okrs.md`, `2_Environment/architecture.md`, `2_Environment/dependencies.md`, `2_Environment/tools.md`, `3_Simulation/design_workflow.md`, `4_Formula/specs.md`
- **Last Updated:** 2026-07-11

### SPEC-007: Code Drift Detection
- **Status:** Active
- **Description:** Formula Agent identifies when code in `5_Symbols` deviates from active specs in `specs.md`
- **Key Behaviors:**
  - After `5_Symbols` implementation, compare code behavior against the active spec
  - Any deviation is flagged with `[DRIFT]` in the relevant spec entry
  - Drift is documented in `llm_thinking_log.md` with the gap analysis
  - Drift must be resolved before the spec gate passes (spec + designs reviewed)
  - If drift is intentional, update the spec first to capture the new behavior, then flag drift as resolved
- **Related Files:** `4_Formula/specs.md`, `4_Formula/llm_thinking_log.md`, `5_Symbols/*`
- **Last Updated:** 2026-07-11

### SPEC-008: Template-Adapted Smoke Test Runner
- **Status:** Active
- **Description:** A dependency-free Python script (`5_Symbols/toolbox/smoke_test.py`) that scans the project's pages and structure, runs the smoke test suite, and generates `6_Semblance/smoke_test_report.md`. Template-adapted: it reads `navigation_config.json` as its source of truth, so any project bootstrapped from this template gets working smoke tests without code changes.
- **Key Behaviors:**
  - Reads `navigation_config.json` (projectMenu + debugMenu) and derives the page/file inventory from it — no hardcoded file lists
  - Checks: config JSON validity, every menu URL resolves to an existing file/folder, required root files exist (`index.html`, `markdown_renderer.html`, `README.md`, `robots.txt`, `sitemap.xml`), social links present in `index.html`, GitHub Pages URL present in `README.md`, 3-way navigation sync (config = `index.html` fallback = `markdown_renderer.html` fallback), stage markdown files not orphaned from the debug menu, no committed secrets patterns, **Root Layout (RULE-005)** — no extra top-level folders/files outside the allowed set
  - Optional `--base-url` mode fetches the deployed site over HTTP and verifies pages return 200 (cloud smoke test); default mode is local filesystem
  - Writes results to `6_Semblance/smoke_test_report.md` in the report format defined in `7_Testing_Known/smoke_tests.md`; exit code 0 = all pass, 1 = failures (CI gate compatible)
  - Failures must be raised as GitHub Issues per the Smoke Tests & GitHub Issues rule
- **Related Files:** `5_Symbols/toolbox/smoke_test.py`, `6_Semblance/smoke_test_report.md`, `7_Testing_Known/smoke_tests.md`, `navigation_config.json`
- **Last Updated:** 2026-09-10

### SPEC-009: Sanity Check Report Loop (7 → 1)
- **Status:** Active
- **Description:** The canonical sanity check report lives in `1_Real_Unknown/sanity_check_report.md`, owned by the Real Agent's sanity check sub-agent. Stage 7 (`7_Testing_Known`) produces the validation data (smoke test results, validation reports, logic chains); the Real Agent consumes that data and publishes the report in Stage 1 — completing the 7 → 1 loop back to the "why".
- **Key Behaviors:**
  - `7_Testing_Known/sanity_check_report.md` is a data-source pointer document, not the report itself; historical reports move to `7_Testing_Known/_obsolete/`
  - The Stage-1 report cites its Stage-7 data inputs (`smoke_tests.md`, `validation_report.md`, `logic.md`, latest `6_Semblance/smoke_test_report.md`)
  - Every sanity check run updates `1_Real_Unknown/risks.md` (new risks added, solved risks moved)
  - Loop: 1 (objectives) → … → 7 (test evidence) → 1 (sanity verdict against objectives)
- **Related Files:** `1_Real_Unknown/sanity_check_report.md`, `1_Real_Unknown/risks.md`, `7_Testing_Known/sanity_check_report.md`, `6_Semblance/smoke_test_report.md`
- **Last Updated:** 2026-07-12

### SPEC-010: Template Consumption by Downstream Projects
- **Status:** Active
- **Description:** This repository is a **template** — other projects start from it. Every consumer-facing file must be reusable without manual archaeology: placeholders are explicit, project-specific values are concentrated, and each agent persona file tells the consumer LLM agent how to bootstrap.
- **Key Behaviors:**
  - Agent instructions carry a "Using This Template" section with the placeholder table and bootstrap steps for consumer LLM agents (`agents.md` consolidated coordinator & personas, and `kilocode.md`)
  - Standard placeholders: `{{PROJECT_NAME}}`, `{{GITHUB_USER}}`, `{{REPO_NAME}}`, `{{PAGES_URL}}`, `{{LINKEDIN_URL}}`, `{{YOUTUBE_URL}}` — consumers search-and-replace these six values
  - Project-specific values live in: `navigation_config.json` (projectMenu), `index.html` (social links, titles), `README.md` (Pages URL), `sitemap.xml`/`robots.txt` (absolute URLs), `supabase/config.toml` under `2_Environment/` (project id)
  - Runtime code must not hardcode the repo where it can derive it (e.g. renderer's GitHub edit URL derives user/repo from the Pages URL)
  - Bootstrap validation: run `python3 5_Symbols/toolbox/smoke_test.py` after replacing placeholders — it is config-driven and needs no adaptation
  - CI/CD is owned by the **Formula Agent**: `.github/workflows/static.yml` runs the smoke test gate, then deploys to GitHub Pages (Continuous Integration → Continuous Delivery → Continuous Deployment)
  - **Refactor / Init prompts** live in `README.md` and must tell the consumer agent to follow RULE-001–005, use Key Vault `/vaults/dp-kv-deliverypilot/secrets` (do not create a new vault), place files in allowed root folders, use the AI harness for bot-driven work (SPEC-014/SPEC-015: packet → validator → `bot/<id>` branch → smoke gate → one PR), copy `4_Formula/bot_spec.md` per bot agent, then nav-sync + smoke-test + commit/push
- **Related Files:** `agents.md`, `kilocode.md`, `.github/workflows/static.yml`, `5_Symbols/toolbox/smoke_test.py`, `README.md`
- **Last Updated:** 2026-10-14

### SPEC-011: Agent Operating Rules (Spec What You Did + Commit/Push)
- **Status:** Active
- **Description:** All agents load `5_Symbols/rules/agent_operating_rules.md` at session start. Standing orders include formulate-as-spec, commit/push, backend deploy target, and default Azure storage.
- **Key Behaviors:**
  - **RULE-001** — After completing work, write or update a `SPEC-XXX` in `4_Formula/specs.md` that describes the behavior as delivered (not only as planned). Docs-only and process work still get a spec or spec update. Reasoning goes in `4_Formula/llm_thinking_log.md`.
  - **RULE-002** — After every logical change, commit and push. Do not batch unrelated changes. If git errors occur, troubleshoot until the push succeeds. Never force-push `main`. Never commit secrets. Follow `5_Symbols/rules/git_conventions.md`.
  - **RULE-003 / RULE-004** — Backend deploy and default storage are specified in SPEC-012.
  - **RULE-005** — Allowed root folders and move-extras are specified in SPEC-013.
  - Agents read the operating-rules file together with `agents.md` and the LLM persona file. The coordinator (`agents.md`) points at this file; it does not replace the 7-stage flow.
  - Debug menu lists the operating-rules file under Stage 5 (`5_Symbols/rules/`).
- **Related Files:** `5_Symbols/rules/agent_operating_rules.md`, `5_Symbols/rules/git_conventions.md`, `4_Formula/specs.md`, `4_Formula/llm_thinking_log.md`, `agents.md`
- **Last Updated:** 2026-09-10

### SPEC-012: Backend Deploy Target + Azure Project Storage (Default Cloudflare vs Stateful Fly.io)
- **Status:** Active
- **Description:** Specifies the deployment target selection policy for application backends and packing strategies:
  1. The **default deployment for systems with no state (stateless)** is **Cloudflare** (Cloudflare Workers / edge functions).
  2. When there are **many HTML files and state is getting saved** (persistent sessions, volume state, multi-file artifact packing, long-running processes, Docker containers), the project uses **Fly.io** to manage packing, bundling, and deployments.
  Both platforms load secrets from Azure Key Vault. Default file/blob persistence is Azure project-based storage.
- **Key Behaviors:**
  - **Default Stateless Deployment (Cloudflare)**:
    - Pure request/response APIs, edge routing, authentication token validation, caching layers, and webhooks with no persistent server state deploy by default to Cloudflare Workers.
    - Static frontend pages with no backend logic stay on GitHub Pages.
  - **Stateful & Multi-HTML Deployment (Fly.io)**:
    - When an application involves **many HTML files** (e.g. multi-page generated suites, simulation carousels, documentation bundles, artifact archives) AND **state is getting saved** (local disk/volume persistence, SQLite/embedded databases, persistent processes, background task queues, WebSockets, or runtime state packing), the project uses **Fly.io**.
    - Fly.io packages the large collection of HTML files alongside the state-saving backend runtime into a single Dockerized container deployment unit with persistent volume mounts (`fly.toml`, Dockerfile).
  - **Credentials from Azure Key Vault**:
    - Both Fly.io and Cloudflare Workers load all credentials from **Azure Key Vault** at deploy or runtime — never from git, Worker source, Docker images, or committed config files.
  - **Default Blob Storage (Azure Storage)**:
    - Default storage for files and blobs is **Azure project-based storage** (Storage account / blob containers scoped to this project). Fly volumes, Cloudflare R2, local disk, and git LFS are not the default. Structured relational data uses Supabase (Postgres); exceptions go in `4_Formula/decisions.md`.
- **Related Files:** `5_Symbols/rules/agent_operating_rules.md` (RULE-003, RULE-004), `2_Environment/Where/fly_io.md`, `2_Environment/Where/cloudflare_workers.md`, `2_Environment/Where/setup_azure.md`, `2_Environment/When/architecture.md`, `4_Formula/specs.md` (SPEC-004)
- **Last Updated:** 2026-10-15

### SPEC-013: Allowed Root Folders (Move Extras Into Stages)
- **Status:** Active
- **Description:** The only allowed root folders are `.claude/skills`, `.github/workflows`, `.kilo/skills`, and the seven stage folders. Agents must move any other root file or folder into the related subfolder of those. A small set of root *files* stays for GitHub Pages, git, and the coordinator.
- **Key Behaviors:**
  - **RULE-005** — Do not create new top-level project folders. Place new work inside the matching allowed folder.
  - Placement: OKRs/tasks → `1_Real_Unknown/`; architecture/tools → `2_Environment/`; designs → `3_Simulation/`; specs → `4_Formula/`; code → `5_Symbols/`; errors/lessons → `6_Semblance/`; tests → `7_Testing_Known/`; Claude skills → `.claude/skills/`; Actions → `.github/workflows/`; Kilo skills → `.kilo/skills/`.
  - After a move: `git mv`, update references, run `nav_sync.py` if a markdown path changed, commit and push.
  - Root **files** that stay: `index.html`, `README.md`, `robots.txt`, `sitemap.xml`, `.gitignore`, `.env.example`, `navigation_config.json`, `LICENSE`, `agents.md` + LLM persona files. `markdown_renderer.html` stays in `5_Symbols/`.
  - Tool caches (`.antigravitycli/`, `node_modules/`, `.env`) are gitignored, not stage folders.
  - Kilo config lives at `.kilo/kilo.json` (not the repo root). Smoke test **Root Layout (RULE-005)** fails if extra root files or folders appear.
- **Related Files:** `5_Symbols/rules/agent_operating_rules.md`, `5_Symbols/rules/file_organization.md`, `agents.md`, `5_Symbols/toolbox/smoke_test.py`, `README.md`, `LICENSE`
- **Last Updated:** 2026-10-14

### SPEC-014: AI Harness — Bot-Driven Development Contract
- **Status:** Active
- **Description:** The machine-runnable contract for bot-driven development. One bot run consumes one task packet and produces one pull request. The bot runs as a Symbols Agent with a Test Agent exit gate — not a new agent system. Runbook: `4_Formula/harness.md`. Interactive chat keeps today's rules; the harness bot uses the ADR-002 split (confirm once on the packet, branch + verifier + PR, human merges to `main`).
- **Key Behaviors:**
  - Task packet has 5 mandatory fields: `id`, `outcome` (one sentence), `allowed paths`, `forbidden paths`, `verifier`. Missing field = bot refuses to start. Packet lives in `1_Real_Unknown/tasks.md` or a `bot-ready` GitHub issue.
  - Loop: read `agents.md` + operating rules + named specs → plan in `llm_thinking_log.md` before editing `5_Symbols/` → branch `bot/<task-id>` from clean `main` → touch only `allowed paths` → run `python3 5_Symbols/toolbox/smoke_test.py` → update spec per RULE-001 (only if packet permits) → open one PR (`bot/<task-id>` → `main`, body = task id + spec id + smoke result + files) → stop, human merges.
  - Stop conditions (mandatory): verifier green or 3 failed attempts; touch outside allowed paths; spec change without packet permission; secrets / force-push / write to `main`; budget exceeded (`1_Real_Unknown/costs.md`); nightly idle guard (uncommitted changes, recent `main` commit, open `wip` PR → skip). Early stop = leave branch, `[PENDING]` in `6_Semblance/fix.log`, error in `6_Semblance/error.log`, bullet in `lessons_learned.md`. Never guess, never auto-merge, never PR on red.
  - One verifier: `python3 5_Symbols/toolbox/smoke_test.py` (SPEC-008), same gate as CI. New checks extend the verifier before the bot widens (Slice 3).
  - The nightly autofix loop (`4_Formula/logging_and_autofix.md` §3) follows this contract with the packet filled from the top Axiom error.
  - Golden tasks gate widening: fix a broken menu link, add a markdown page + nav-sync, refuse a secret commit.
- **Slice-3 status (2026-10-08):** live runs complete on supervised branches — TSK-032 (PR #3 merged, red 10/11 → green 11/11, landed `harness.yml` guard), TSK-033 (PR #4 merged, red 10/11 → green 11/11), TSK-034 refusal with untouched tree. Evidence: `7_Testing_Known/harness_golden_report.md`. Verifier widening **not needed** (existing checks decided all three). **Bot-ready intake is OPEN** — post-merge smoke on `main` is 11/11 green.
- **Related Files:** `4_Formula/harness.md`, `4_Formula/decisions.md` (ADR-002), `4_Formula/logging_and_autofix.md`, `2_Environment/github_agent.md`, `1_Real_Unknown/tasks.md`, `5_Symbols/toolbox/smoke_test.py`, `.github/workflows/static.yml`
- **Last Updated:** 2026-10-08

### SPEC-015: Harness Skill + Packet Validator (Slice 2)
- **Status:** Active
- **Description:** The executable front door of the harness. `.claude/skills/harness/SKILL.md` runs the six-step contract (validate → branch → implement → smoke gate → spec update → one PR); `5_Symbols/toolbox/harness_packet.py` ACCEPTs or REFUSEs the packet before the bot touches the tree. Dry-run evidence in `7_Testing_Known/harness_slice2_report.md`. Live bot-run proof of TSK-032–034 (Slice 3 gate) still requires a real runner — a chat session cannot validate the detached bot.
- **Key Behaviors:**
  - Packet validation runs first; REFUSE = no tree changes, `[PENDING]` in `6_Semblance/fix.log`, stop.
  - Validator enforces the 5 mandatory fields, `TSK-NNN` id, the single verifier string, `main` in forbidden paths, and the secrets-in-git refusal.
  - Skill never duplicates rules — it points at `4_Formula/harness.md` and SPEC-014.
- **Related Files:** `.claude/skills/harness/SKILL.md`, `5_Symbols/toolbox/harness_packet.py`, `7_Testing_Known/harness_slice2_report.md`, `4_Formula/harness.md`
- **Last Updated:** 2026-10-08

### SPEC-016: Excalidraw Wireframes & 1_Real_Unknown Sync
- **Status:** Active
- **Description:** Excalidraw wireframes in `3_Simulation/` serve as the visual bridge translating user problem statements, hypotheses, and OKRs from `1_Real_Unknown/` into concrete UI layouts and flows. All visual wireframes must remain synchronized with `1_Real_Unknown/` requirements, and this synchronization is validated by the Formula Agent as a mandatory gating condition before code is written in `5_Symbols/`.
- **Key Behaviors:**
  - **Tool Standard**: Excalidraw is the primary wireframing tool for rapid visual prototyping, interface layout, and journey modeling in `3_Simulation/`.
  - **Artifact Formats**: Wireframes are maintained as `.excalidraw` source files with exported `.svg` (vector) and `.png` (raster) files for inclusion in documentation and the auto-updating image carousel on `index.html`.
  - **Sync Requirement**: Every wireframe element must map directly to an active problem definition, OKR, or question in `1_Real_Unknown/`. When items in `1_Real_Unknown/` change, corresponding wireframes must be updated before specs are finalized.
  - **Formula Gating**: The Formula Agent inspects `3_Simulation/` wireframes during spec creation (`4_Formula/specs.md`). Code implementation in `5_Symbols/` is blocked if wireframes diverge from `1_Real_Unknown/` or if UI features lack a corresponding Excalidraw wireframe.
- **Related Files:** `3_Simulation/README.md`, `3_Simulation/design_workflow.md`, `1_Real_Unknown/README.md`, `1_Real_Unknown/problem_statement.md`, `1_Real_Unknown/okrs.md`, `4_Formula/README.md`, `4_Formula/specs.md`
- **Last Updated:** 2026-10-14

### SPEC-017: Master Review & Project-Scoped Azure Feedback Storage
- **Status:** Active
- **Description:** An in-browser inspection suite and file carousel in `5_Symbols/deliverypilot/master_review/` enabling developers and reviewers to audit every file across all 7 architectural stages in sequence. Feedback, reviews, and status notes are persisted to an isolated Azure Blob Storage container scoped to each consumer project, with fail-soft local storage and cookie chunking. `5_Symbols/` is partitioned into `project/` (consumer app code) and `deliverypilot/` (framework tooling).
- **Key Behaviors:**
  - **Stage Sequence Review**: Inspects all repository files starting from `1_Real_Unknown/` through `7_Testing_Known/`, generated via `5_Symbols/toolbox/gen_repo_files.py`.
  - **Subfolder Decoupling**: Framework tools live under `5_Symbols/deliverypilot/` (e.g. `master_review/`), while project-specific application logic lives under `5_Symbols/project/`.
  - **Per-Project Azure Container**: Each project implementing `delivery-pilot-template` resolves its own container name dynamically (via query param `?project=`, `window.PROJECT_NAME`, GitHub Pages repo path, or `{{PROJECT_NAME}}` placeholder), targeting `https://<account>.blob.core.windows.net/<project-container>/master_review_state.json`.
  - **Zero-Collision Cloud Feedback**: Different projects deploying this template never overwrite each other's review notes or verification states.
  - **Fail-Soft Storage**: When Azure credentials or network access are unavailable, feedback is automatically persisted to browser cookies and localStorage, with a one-click manual "Push to Azure" sync once cloud credentials are provided.
  - **Multi-Format Previews**: Live in-frame preview supports Markdown, HTML, Code/Config text, PDF, and images using portable relative links (`../../../`).
- **Related Files:** `5_Symbols/deliverypilot/master_review/index.html`, `5_Symbols/deliverypilot/master_review/styles.css`, `5_Symbols/deliverypilot/master_review/app.js`, `5_Symbols/deliverypilot/master_review/repo_files.json`, `5_Symbols/toolbox/gen_repo_files.py`, `5_Symbols/project/README.md`, `5_Symbols/deliverypilot/README.md`, `4_Formula/specs.md`, `navigation_config.json`
- **Last Updated:** 2026-10-14

### SPEC-018: Leading Underscore Directory Overview Pattern (_README.md)
- **Status:** Active
- **Description:** Stage directories and primary subfolders throughout the repository use `_README.md` (leading underscore) instead of standard `README.md` as their directory overview and entry-point document. The leading underscore guarantees alphabetical sort priority across file systems, IDEs, and GitHub browsers, while distinguishing folder index guides from content files. Root directory maintains `_README.md` with a `README.md -> _README.md` symlink for GitHub homepage compatibility.
- **Key Behaviors:**
  - **Directory Pinned Sorting**: In ASCII/Unicode collation (`_` < `a-z`), `_README.md` automatically pins to the top of file trees in VS Code, terminal listings (`ls`), and GitHub file trees, allowing human reviewers and LLM agents to immediately locate folder guides.
  - **Stage-Wide Adoption**: Applied consistently across all stages (`1_Real_Unknown/_README.md`, `2_Environment/_README.md`, `3_Simulation/_README.md`, `4_Formula/_README.md`, `5_Symbols/_README.md`, `5_Symbols/project/_README.md`, `5_Symbols/deliverypilot/_README.md`, `6_Semblance/_README.md`, `7_Testing_Known/_README.md`).
  - **Root Symlink Dual-Compatibility**: The repository root maintains `_README.md` as the canonical document while providing a symlink `README.md -> _README.md` so that the GitHub web interface natively displays the repository overview.
  - **Navigation & Renderer Integration**: `5_Symbols/toolbox/nav_sync.py` and `navigation_config.json` target `_README.md` for stage parent items. `5_Symbols/markdown_renderer.html` resolves `_README.md` by default when directory paths or empty file queries are supplied.
  - **Patterns Reference**: Documented in `1_Real_Unknown/How/patterns.md` as Pattern 1 of the delivery-pilot framework.
- **Related Files:** `1_Real_Unknown/_README.md`, `1_Real_Unknown/How/patterns.md`, `5_Symbols/toolbox/nav_sync.py`, `5_Symbols/toolbox/smoke_test.py`, `5_Symbols/markdown_renderer.html`, `navigation_config.json`, `_README.md`, `README.md`
- **Last Updated:** 2026-10-14

### SPEC-019: AI Harness Triad Architecture (Channel, Compute, Bot)
- **Status:** Active
- **Description:** Formally defines how the Delivery Pilot Template acts as the operational substrate for autonomous AI harnesses, binding three interconnected abstractions: the Channel (intake & review layer), the Compute (execution runtime & infrastructure layer), and the Bot (constrained actor executing the 7-stage contract).
- **Key Behaviors:**
  - **The Channel**: Defines inbound intent (interactive developer chat, `bot-ready` GitHub Issues, automated telemetry/Axiom error events) and outbound reviews (pull requests with strict CI guards, Master Review stored in Azure Blob Storage).
  - **The Compute**: Defines agent execution environments (local CLI runners, GitHub Actions virtual machines), verification compute (`smoke_test.py`), deployment compute (Fly.io containers, Cloudflare Workers, Pages), and secure storage (Azure Key Vault, Blob Storage).
  - **The Bot**: Constrained to act as a Symbols Agent with a Test Agent exit gate (`SPEC-014`). Operates strictly on a task packet with 5 mandatory fields, a dedicated branch `bot/<task-id>`, zero secret exposure, and opens a single PR requiring human merge. Cataloged in `4_Formula/bot_spec.md`.
  - **Template Substrate**: The template provides the stage lineage, gating rules, and single verifier exit gate, preventing unconstrained hallucination and breaking changes.
- **Related Files:** `1_Real_Unknown/How/ai_harness.md`, `1_Real_Unknown/How/patterns.md`, `4_Formula/harness.md`, `4_Formula/bot_spec.md`, `5_Symbols/toolbox/smoke_test.py`, `5_Symbols/toolbox/harness_packet.py`, `.github/workflows/harness.yml`
- **Last Updated:** 2026-10-14

### SPEC-020: Consolidated Agent Persona & Coordinator Architecture
- **Status:** Active
- **Description:** Consolidates model-specific personas for Claude (`claude.md`), Gemini (`gemini.md`), GitHub Copilot (`copilot.md`), and Kilo Code (`kilocode.md`) directly into `agents.md`. Eliminates file duplication and cross-persona maintenance drift while preserving individual LLM specializations (Claude skills & MCPs, Gemini multimodal analysis, Copilot Actions CI/CD, Kilo Code local indexing & precision coding).
- **Key Behaviors:**
  - **Single Source of Truth**: `agents.md` serves as both universal coordinator for the 7 stages and comprehensive repository for model-specific personas.
  - **Consolidated Personas**: Includes dedicated sections for Claude (skills, MCP servers, error loop), Gemini (multimodal inspection in `3_Simulation/`, AI stack), Copilot (Actions CI/CD, PR pipelines), and Kilo Code (local nomic indexing, Qdrant vectors, offline-resilient execution).
  - **Clean Root Footprint**: Retires all standalone persona files (`claude.md`, `gemini.md`, `copilot.md`, `kilocode.md`), keeping only `agents.md` at the repository root in full accordance with `RULE-005`.
  - **Tool & Navigation Alignment**: `5_Symbols/toolbox/nav_sync.py` and `navigation_config.json` route to `agents.md` as the unified coordinator and persona reference.
- **Related Files:** `agents.md`, `5_Symbols/toolbox/nav_sync.py`, `5_Symbols/toolbox/smoke_test.py`, `navigation_config.json`
- **Last Updated:** 2026-10-15

### SPEC-021: Strict DeliveryPilot Encapsulation & Pure ProjectMenu Partitioning
- **Status:** Active
- **Description:** Relocates all delivery-pilot framework code pages (`markdown_renderer.html`, `artifacts_carousel.html`, `master_review/`) under `5_Symbols/deliverypilot/` and strictly isolates all framework navigation behind the floating debug menu icon. Enforces that `projectMenu` contains only consumer project/product pages (e.g. `index.html`, `calendar_view.html`), preventing delivery-pilot framework pages (OKRs, Kanban, stage documentation) from leaking into the end-user product interface.
- **Key Behaviors:**
  - **Framework Subfolder Relocation**: All deliverypilot-specific UI pages are stored in `5_Symbols/deliverypilot/` (`markdown_renderer.html`, `artifacts_carousel.html`, `master_review/`).
  - **Path Shift Resilience**: Root asset fetching, navigation config fetching, and back navigation in deliverypilot HTML files dynamically reference root via two-level traversal (`../../` prefix instead of `../`).
  - **Strict `projectMenu` Purity**: `projectMenu` in `navigation_config.json` and fallback configurations strictly excludes framework and stage documentation. Framework pages are accessible exclusively through the debug menu overlay (`debugMenu`).
  - **Dynamic Link Routing**: In `index.html` and other entry points, non-HTML relative links are automatically wrapped in `5_Symbols/deliverypilot/markdown_renderer.html?file=${finalUrl}`, while HTML pages link directly.
  - **Single Source of Truth Verification**: `5_Symbols/toolbox/nav_sync.py` and `5_Symbols/toolbox/smoke_test.py` target `5_Symbols/deliverypilot/markdown_renderer.html` and validate 11/11 checks.
- **Related Files:** `navigation_config.json`, `index.html`, `5_Symbols/deliverypilot/markdown_renderer.html`, `5_Symbols/deliverypilot/artifacts_carousel.html`, `5_Symbols/toolbox/nav_sync.py`, `5_Symbols/toolbox/smoke_test.py`, `5_Symbols/_README.md`, `5_Symbols/deliverypilot/_README.md`
### SPEC-022: Stage 1 Golden Circle Taxonomy Subfolders (Why, How, What)
- **Status:** Active
- **Description:** Groups markdown documentation inside `1_Real_Unknown/` into three Golden Circle subdirectories (`Why/`, `How/`, `What/`) with pinned `_README.md` metadata indices in each. Resolves root stage clutter and provides cognitive separation between problem framing (*Why*), governance and operational patterns (*How*), and concrete targets and action logs (*What*).
- **Key Behaviors:**
  - **Directory Partitioning**:
    - `Why/`: Problem statements, user requirements, open questions, and testable hypotheses.
    - `How/`: Kanban board, costs tracker, risk register, sanity check report, lineage mindmap, architectural patterns, and AI harness triad.
    - `What/`: OKRs, multi-agent task phases, immediate todos, and comprehensive prompt execution logs.
  - **Pinned `_README.md` Indices**: Every subfolder contains a dedicated `_README.md` explaining its purpose and upstream/downstream connections per SPEC-018.
  - **Stage Root Index**: `1_Real_Unknown/_README.md` serves as the stage entry point linking into `Why/`, `How/`, and `What/`.
  - **Navigation & Verifier Sync**: `5_Symbols/toolbox/nav_sync.py` reflects the subfolder hierarchy in the unified debug menu (82 entries), and `5_Symbols/toolbox/smoke_test.py` validates that 0 documents are orphaned and all links resolve.
- **Related Files:** `1_Real_Unknown/_README.md`, `1_Real_Unknown/Why/_README.md`, `1_Real_Unknown/How/_README.md`, `1_Real_Unknown/What/_README.md`, `1_Real_Unknown/How/mindmap.md`, `1_Real_Unknown/How/patterns.md`, `5_Symbols/toolbox/nav_sync.py`, `navigation_config.json`, `index.html`, `5_Symbols/deliverypilot/markdown_renderer.html`
- **Last Updated:** 2026-10-14

### SPEC-023: Repository Link Integrity & Automated Broken Link Remediation
- **Status:** Active
- **Description:** Defines the link validation contract and automated toolchain for verifying internal markdown and HTML links across the entire repository. Guarantees that internal relative hyperlinks, asset references, and cross-stage documentation dependencies resolve cleanly without 404s, especially following directory restructurings, refactors, or file relocations.
- **Key Behaviors:**
  - **Comprehensive Multi-Format Parsing**: Scans all `.md` and `.html` files in the repository (excluding VCS `.git`, cache `.gemini`, `node_modules`, and obsolete directories). Extracts markdown links `[text](target)`, inline images `![alt](target)`, and HTML attributes (`href="target"`, `src="target"`).
  - **Intelligent Syntax Exclusions**: Ignores external protocols (`http://`, `https://`, `mailto:`, `ftp://`, etc.), page fragment anchors (`#...`), code block examples (fenced ` ``` ` and ` ~~~ ` in Markdown), and template expressions (`{{...}}`, `${...}`).
  - **Path Normalization & Resolution**: Cleans target URLs by stripping queries (`?...`) and anchor fragments (`#...`), decoding percent-encoded characters, and normalizing relative paths against the containing document's directory (or repo root for leading `/`).
  - **Automated Verification Script**: Provides `5_Symbols/toolbox/check_links.py` as an executable verification tool with exit codes (0 = all pass, 1 = broken links detected) suitable for pre-commit hooks and CI pipelines.
  - **Integrated Smoke Testing**: Integrates link verification into `5_Symbols/toolbox/smoke_test.py` as an active test check (Check 12), ensuring no pull request or deployment occurs with broken cross-references.
  - **Self-Healing Remediation Protocol**: When structural changes occur (e.g. stage partitioning, subfolder creation), running `check_links.py` is mandatory. Identified broken links must be remediated immediately in the same change cycle.
- **Related Files:** `5_Symbols/toolbox/check_links.py`, `5_Symbols/toolbox/smoke_test.py`, `4_Formula/specs.md`, `7_Testing_Known/smoke_tests.md`
- **Last Updated:** 2026-10-14

### SPEC-024: Project Menu Root Link Resolution & /index.html Resilience
- **Status:** Active
- **Description:** Mandates that all project-facing pages (e.g., `index.html`, `5_Symbols/calendar_view.html`, and any future consumer project pages configured in `projectMenu`) maintain functional, portable links to the project root (`index.html` / `/index.html`). Guarantees that whether links are declared as root-absolute (`/index.html`), root-relative (`index.html`), or parent-relative (`../index.html`), they resolve seamlessly without 404 errors across both local development servers (e.g., port 30080–30090) and subpath deployments like GitHub Pages (`https://<user>.github.io/<repo>/`).
- **Key Behaviors:**
  - **Leading-Slash Normalization**: Navigation compilation scripts and menu parsers in `index.html` and other project pages must normalize `url: "/index.html"` and `url: "index.html"` equivalently, removing leading slashes when compiling relative links so that subpath hosting environments (such as GitHub Pages `/<repo>/`) never resolve to the root domain origin (which causes 404s).
  - **Depth-Aware Relative Resolution**:
    - Repository root (`depth = 0`, e.g. `index.html`): Home link resolves to `index.html`.
    - Subfolder level 1 (`depth = 1`, e.g. `5_Symbols/calendar_view.html`): Home link resolves to `../index.html`.
    - DeliveryPilot framework level 2 (`depth = 2`, e.g. `5_Symbols/deliverypilot/markdown_renderer.html`): Home link resolves to `../../index.html`.
    - Master Review level 3 (`depth = 3`, e.g. `5_Symbols/deliverypilot/master_review/index.html`): Home link resolves to `../../../index.html`.
  - **Universal Project Menu Accessibility**: Every user-facing project page in `projectMenu` must provide accessible top-level navigation back to Home (`index.html`) and between active project views.
  - **Runtime Interception & Fail-Soft Routing**: Project HTML pages include a client-side link resolution guard that intercepts clicks targeting `/index.html` or `/` and routes them to the correct depth-relative path or GitHub Pages repository base path, guaranteeing fail-soft navigation.
  - **Automated Verifier Coverage**: `5_Symbols/toolbox/smoke_test.py` (Check 3 & Check 11) and `5_Symbols/toolbox/check_links.py` actively validate that all project menu entries (including `/index.html` variations) resolve to valid filesystem targets and respond with HTTP 200 in deployed verification runs.
- **Related Files:** `navigation_config.json`, `index.html`, `5_Symbols/calendar_view.html`, `5_Symbols/deliverypilot/markdown_renderer.html`, `5_Symbols/deliverypilot/artifacts_carousel.html`, `5_Symbols/deliverypilot/master_review/index.html`, `5_Symbols/toolbox/smoke_test.py`, `5_Symbols/toolbox/check_links.py`, `4_Formula/specs.md`, `4_Formula/navigation.md`
- **Last Updated:** 2026-10-15

### SPEC-025: Stage 2 Environment Spatiotemporal Partitioning (When & Where)
- **Status:** Active
- **Description:** Organizes all documentation in `2_Environment/` into two distinct cognitive subfolders (`When/` and `Where/`) with dedicated `_README.md` index files, complementing Stage 1's `Why/`, `How/`, and `What/` taxonomy. Resolves root environment directory clutter and separates temporal execution rules and tool governance (*When*) from spatial platforms, hosting runtimes, and workstation configurations (*Where*).
- **Key Behaviors:**
  - **Directory Separation**:
    - `When/`: Architecture blueprints, product rules, tools overview, toolstack rationale, dependency cross-matrices, AI stack selection, GitHub auto-fix agent, MCP servers, superskills, LLM tool governance, navigation architecture, and authoring extensions.
    - `Where/`: GitHub Pages frontend static hosting, Cloudflare Workers edge compute, Fly.io container backends, Supabase Postgres database, Axiom structured logging, Azure Key Vault & Blob storage, localhost preview server policies (30,000+), macOS workstation setup, and Windows workstation setup.
  - **Pinned Index Navigation**:
    - `2_Environment/_README.md` serves as stage entry point explicitly documenting that markdowns are partitioned into `When/` and `Where/`.
    - `2_Environment/When/_README.md` catalogs temporal lifecycle triggers and tool boundaries.
    - `2_Environment/Where/_README.md` catalogs infrastructure platforms, hosting targets, and datastores.
  - **Automated Navigation Synchronization**:
    - `5_Symbols/toolbox/nav_sync.py` organizes the debug menu under `   ├─ ⏰ When` and `   └─ 🌐 Where` trees (84 synced entries).
    - `5_Symbols/toolbox/smoke_test.py` validates that 0 markdown documents are orphaned from menus and all URLs resolve.
    - `5_Symbols/toolbox/check_links.py` verifies all intra-stage (`../Where/...`, `../When/...`) and cross-stage (`../../...`) links are valid.
- **Related Files:** `2_Environment/_README.md`, `2_Environment/When/_README.md`, `2_Environment/Where/_README.md`, `5_Symbols/toolbox/nav_sync.py`, `navigation_config.json`, `index.html`, `5_Symbols/deliverypilot/markdown_renderer.html`, `1_Real_Unknown/How/mindmap.md`
- **Last Updated:** 2026-10-15

### SPEC-026: Simulation Excalidraw Wireframe Carousel & Visual Inspector
- **Status:** Active
- **Description:** Deploys a dedicated visual file carousel and interactive Excalidraw vector viewer in `3_Simulation/` (`excalidraw_carousel.html` with shortcut alias `carousel.html`) for Stage 3 wireframes, architecture diagrams, and agent flows. Provides browser-side vector rendering of `.excalidraw` JSON, companion SVG vector preview, raw schema inspection, element breakdown, pan/zoom, autoplay, and web editor export, enforcing design-first visual contracts before code implementation.
- **Key Behaviors:**
  - **Vector Parsing & Rendering Engine**: Browser-side engine dynamically parses `.excalidraw` schema elements (rectangles, diamonds, ellipses, multiline text, connection lines, arrows, stroke/fill colors, rounded corners) and outputs responsive SVGs with zero external runtime dependencies.
  - **Multi-Tab Inspection**:
    - *Interactive Viewer*: Vector diagram canvas with pan/drag and zoom controls (40% to 300%, fit-to-screen).
    - *Companion SVG*: Direct native embedding of exported `.svg` companion vectors.
    - *Raw JSON*: Syntax-highlighted `.excalidraw` schema viewer with one-click copy.
    - *Elements Breakdown*: Tabular element inspector indexing type, ID, coordinates (`x, y, w, h`), colors, and text content.
  - **Carousel Navigation & Controls**:
    - Previous and Next controls with keyboard arrow shortcuts (`ArrowLeft` / `ArrowRight`).
    - Thumbnail strip with active slide indicators, slide count badges, and dot progress markers.
    - Autoplay toggle (play/pause with 5-second interval timer).
  - **Lineage & Formula Gate (SPEC-016)**:
    - Every slide links upstream to `1_Real_Unknown/` tasks/problems and downstream to `4_Formula/` specs.
    - Gates code in `5_Symbols/` until wireframes are verified against problem statements and OKRs.
  - **Integrated Two-Menu System & Resilience**:
    - Pinned header with Home navigation (`../index.html`), Stage 3 badge, and slide title.
    - Slide-out debug navigation drawer loaded from `../navigation_config.json` (synced via `5_Symbols/toolbox/nav_sync.py`).
    - Fail-soft runtime interception for `/index.html` links (`SPEC-024`).
- **Related Files:** `3_Simulation/excalidraw_carousel.html`, `3_Simulation/carousel.html`, `3_Simulation/carousel_config.json`, `3_Simulation/feature_wireframe.excalidraw`, `3_Simulation/feature_wireframe.svg`, `3_Simulation/system_architecture.excalidraw`, `3_Simulation/system_architecture.svg`, `3_Simulation/agentic_workflow.excalidraw`, `3_Simulation/agentic_workflow.svg`, `3_Simulation/_README.md`, `3_Simulation/design_workflow.md`, `5_Symbols/toolbox/nav_sync.py`, `4_Formula/specs.md`
- **Last Updated:** 2026-10-15

### SPEC-027: Document Wikilinks Specification & Knowledge Graph Canvas Viewer
- **Status:** Active
- **Description:** Enforces explicit cross-stage and intra-stage document relationships across the delivery pilot repository using standard wikilinks syntax (`[[target|relationship]]`). Establishes a transparent dependency lineage network and zero-orphan documentation topology. Provides a dedicated, interactive HTML5 Canvas force-directed relationship graph viewer in `1_Real_Unknown/Why/knowledge_graph.html` paired with an automated graph generation engine in `5_Symbols/toolbox/gen_graph.py` to inspect nodes, identify unconnected orphan documents, and provide instant actionable feedback for linking.
- **Key Behaviors:**
  - **Wikilink Syntax & Semantics**:
    - Format: `[[target|relationship]]` where `target` specifies the target document (filename or relative path) and `relationship` describes the exact semantic relationship (e.g., `depends on`, `formalizes`, `specifies`, `validates`, `derives from`).
    - Agents and human contributors must link all new and modified markdown files to upstream rationale and downstream deliverables.
  - **Zero-Orphan Policy**:
    - Mandated in `agents.md` and `5_Symbols/rules/agent_operating_rules.md`.
    - Every documentation file must maintain at least one inbound or outbound link to prevent isolated or stale specifications.
  - **Canvas-Based Knowledge Graph Viewer (`1_Real_Unknown/Why/knowledge_graph.html`)**:
    - **Physics Simulation Stabilization**: Cooling force-directed layout with a 45-step pre-warm loop in `initGraph()`, decaying alpha temperature schedule (`0.35 → 0.003`), progressive damping (0.80 to 0.64), and deadband velocity cutoff (`< 0.02`) that eliminates continuous drift and brings the graph to a stable, motionless rest on initial load.
    - **Physics Controls**: Manual freeze toggle (`#togglePhysicsBtn`) and reheat/re-layout button (`#reheatBtn`) with real-time status indication (Cooling, Stabilized, Frozen).
    - **Stage Colors 1–7 Preservation**: All nodes permanently preserve their stage folder identity color (Stage 1 Violet `#8b5cf6`, Stage 2 Cyan `#06b6d4`, Stage 3 Green `#10b981`, Stage 4 Amber `#f59e0b`, Stage 5 Red `#ef4444`, Stage 6 Pink `#ec4899`, Stage 7 Blue `#3b82f6`). Orphan nodes are distinguished by an outer pulsing dashed orange ring and orange `!` warning badge without overriding stage color identity.
    - **Stage Colors Legend Bar & Tag Filters**: Pinned floating stage color legend strip (`.stage-legend-bar`) displaying color tags for stages 1 to 7 with live node counts, stage number identifiers (`1_` to `7_`), and click-to-filter interaction synchronized with glowing color pills in `.stage-filters-strip`.
    - **Hover Inside & Notes (TSK-054)**: Floating `#hoverPreviewCard` displaying document excerpts and notes on hover, plus in-browser note taking with `localStorage` persistence, canvas note markers (`✎`), and Markdown export.
    - **Orphan Isolation & Remediation**: Quick toggle (`⚠️ Orphans Only`) that isolates unlinked files and provides instant wikilink suggestions in the Document Inspector.
    - **Document Inspector & Navigation**: Sidebar displaying metadata, in/out degrees, and direct link to `5_Symbols/deliverypilot/markdown_renderer.html`.
  - **Automated Extraction & Generation Engine (`5_Symbols/toolbox/gen_graph.py`)**:
    - Scans all workspace Markdown and HTML documents.
    - Extracts `[[target|relationship]]` wikilinks and standard Markdown reference links, extracts document excerpts (`get_excerpt`), normalizes cross-stage paths, resolves aliases, tallies in/out degrees, tags orphan status (`degree == 0`), and exports structured JSON to `1_Real_Unknown/Why/graph_data.json`.
- **Related Files:** `agents.md`, `5_Symbols/rules/agent_operating_rules.md`, `1_Real_Unknown/Why/knowledge_graph.html`, `1_Real_Unknown/Why/graph_data.json`, `5_Symbols/toolbox/gen_graph.py`, `5_Symbols/toolbox/nav_sync.py`, `4_Formula/specs.md`
- **Last Updated:** 2026-10-15

### SPEC-028: Platform API Access (Fly.io + GitHub) with Key Vault Keys
- **Status:** Active
- **Description:** Every project spawned from the template can reach deployed Fly.io machines and the shared GitHub-hosted configuration through one stdlib-only client. API keys (`FLY-API-TOKEN`, `GITHUB-AGENT-TOKEN`) are stored only in the shared Azure Key Vault `dp-kv-deliverypilot` and resolved at runtime; `2_Environment/platform_config.json` holds non-secret pointers only.
- **Key Behaviors:**
  - `platform_api.py` lists Fly apps/machines, detects unapproved running machines (drift guard), and fetches shared config files via the GitHub Contents API.
  - Secret resolution: Key Vault (`az keyvault secret show`) first, then env fallback for CI; values are never printed or persisted.
  - `/bootstrap-template` configures the pointers and verifies with `platform_api.py check`.
  - `.github/workflows/platform-drift.yml` runs the drift guard on demand via `AZURE_CREDENTIALS`.
- **Related Files:** `5_Symbols/toolbox/platform_api.py`, `2_Environment/platform_config.json`, `2_Environment/Where/platform_api.md`, `2_Environment/Where/fly_io.md`, `2_Environment/Where/setup_azure.md`, `.github/workflows/platform-drift.yml`, `.claude/skills/bootstrap-template/SKILL.md`
- **Last Updated:** 2026-10-30

### SPEC-029: Product-First Home Page — Framework Hidden Behind the Debug Button
- **Status:** Active
- **Description:** The Delivery Pilot framework is the toolkit used to build and fix the project in hand; it is not the product. The root `index.html` therefore shows only the consumer project, and every piece of framework material (7-stage timeline, simulation carousel, version badge, stage/agent links) lives inside the bottom-right debug button overlay. Extends [[specs.md#SPEC-021|extends]] SPEC-021 from the menu to the page body.
- **Key Behaviors:**
  - **Product view**: header logo + hero show the project name (`{{PROJECT_NAME}}` placeholder) and two placeholder project cards ("What This Project Does", "Get Started"); no stage, spec or framework content is visible by default.
  - **Debug overlay**: a collapsible `<details id="frameworkPanel">` "Delivery Pilot Framework" section (collapsed by default) holds the 7-stage timeline and the Simulation & Wireframes carousel, above the searchable debug link list. The overlay scrolls as one panel.
  - **Toggle**: the bottom-right button (`#debugToggle`) opens/closes the overlay; state persists via the `debug` cookie (unchanged).
  - Consumer projects replace the hero/cards with their product UI and must not move framework content back into the page body.
- **Related Files:** `index.html`, `5_Symbols/calendar_view.html`, `navigation_config.json`, [[navigation.md|specifies]], [[3_Simulation/menu_design.md|relates to]]
- **Last Updated:** 2026-12-01

### SPEC-030: Project-Scoped Stage Notes in Azure Storage (Feedback In, Bulk Build Out)
- **Status:** Active
- **Description:** Each project built from the template has a note store in its own Azure Blob container (RULE-004). The owner leaves short notes against a stage (Real objectives, Environment updates, …). An agent pulls the open notes and builds them in bulk, then marks them applied with the commit SHA. Complements [[specs.md#SPEC-017|relates to]] (file-level review) with stage-level change requests.
- **Key Behaviors:**
  - **Storage**: `<account>/<container>/stage_notes.json`; `account` and `auth_mode` come from `stage_notes` in [[2_Environment/platform_config.json|configured by]]; container defaults to `dp-<repo-name>`. Read-modify-write guarded by ETag (`--if-match` / `--if-none-match *`) with 3 retries.
  - **No secrets in repo or browser**: Azure is reached through the Azure CLI. `auth_mode: key` makes the CLI look up the account key at runtime; `login` requires the Storage Blob Data Contributor role.
  - **Fail-soft**: if Azure is unreachable, notes go to `~/.cache/delivery-pilot/<container>.json` and the UI shows a warning. On GitHub Pages (no server) notes stay in localStorage and can be pushed later with **Push local notes to Azure**.
  - **API** (`stage_notes.py serve`, bound to 127.0.0.1): `GET /api/notes`, `POST /api/notes` (single or `{notes:[…]}` up to 200), `POST /api/notes/status`, `POST /api/notes/delete`. Cross-origin POSTs are refused (403), unknown stages 400, body capped at 64 KB.
  - **Note model**: `{id, stage, topic, text, author, status: open|applied, created, applied_at, applied_commit}`.
  - **Bulk build loop**: `pull` → `1_Real_Unknown/What/stage_notes_inbox.md` (open notes grouped by stage) → agent applies notes upstream-first and preserves project pages → commit + push → `applied <ids> --commit <sha>`. `prompt` prints the agent prompt.
  - **UI**: `5_Symbols/deliverypilot/stage_notes.html` (stage + topic suggestions per stage, filters, mark applied, export, copy prompt), linked from the debug menu and the framework panel only (SPEC-029).
- **Related Files:** `5_Symbols/toolbox/stage_notes.py`, `5_Symbols/deliverypilot/stage_notes.html`, `1_Real_Unknown/What/stage_notes_inbox.md`, `2_Environment/platform_config.json`, `_README.md`, [[2_Environment/_README.md|relates to]]
- **Last Updated:** 2026-12-01

### SPEC-031: Delivery Pilot Logo Button — Pages & Stage Notes Entry Point
- **Status:** Active
- **Description:** The bottom-right debug button on every page is the Delivery Pilot logo, which marks it as the single entry point to the framework. Clicking it opens the panel with a quick stage note at the top, then the framework panel and the searchable page links. Extends [[specs.md#SPEC-029|extends]] SPEC-029 and [[specs.md#SPEC-030|uses]] SPEC-030.
- **Key Behaviors:**
  - **Assets**: `3_Simulation/deliverypilot_logo_96.webp` (≈5 KB) and `_256.webp` (≈24 KB) are cropped to the circle from `3_Simulation/deliverypilot_logo.jpeg` (2.6 MB, its checkerboard is baked in, not transparent) with an alpha mask, served with `srcset` 1x/2x. Never reference the full JPEG from a page.
  - **Pages**: `index.html`, `1_Real_Unknown/Why/knowledge_graph.html`, `3_Simulation/excalidraw_carousel.html`, `5_Symbols/deliverypilot/markdown_renderer.html`, `5_Symbols/deliverypilot/artifacts_carousel.html` use `<img>` in `#debugToggle` with paths relative to the page.
  - **Panel (index.html)**: header with logo + "Delivery Pilot"; **Quick stage note** (stage select + text → `POST /api/notes`, falling back to localStorage key `dp_stage_notes_<repo|local>`, shared with `stage_notes.html`); collapsible framework panel; searchable page list.
- **Related Files:** `index.html`, `3_Simulation/deliverypilot_logo.jpeg`, `3_Simulation/deliverypilot_logo_96.webp`, `3_Simulation/deliverypilot_logo_256.webp`, `5_Symbols/deliverypilot/stage_notes.html`, `_README.md`
- **Last Updated:** 2026-12-01

---

## Spec Template

```markdown
### SPEC-XXX: [Feature Name]
- **Status:** Active | Draft | Deprecated
- **Description:** What this feature does
- **Key Behaviors:**
  - Behavior point 1
  - Behavior point 2
- **Related Files:** `path/to/file`
- **Last Updated:** YYYY-MM-DD
```



