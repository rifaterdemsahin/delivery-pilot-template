# 📓 Lessons Learned & Active Reflection Journal

> This log captures retrospectives, insights, and lessons learned during development milestones.

---

## 📅 2026-05-31: Stage 1 Kanban Implementation & Navigation Setup

### What went well
- Created a standard Markdown-based `kanban.md` that traces tasks back to the 7-Stage Framework.
- Updated the centralized navigation menus (`navigation_config.json`, fallback JSON objects in `index.html`, and `markdown_renderer.html`) to expose the Kanban board as a direct debug option.
- Verified how `markdown_renderer.html` resolves directory paths (defaults to `README.md`) and correctly formatted links.

### Gaps & Challenges
- Navigation fallbacks are duplicated in `index.html` and `markdown_renderer.html`. In the future, it might be cleaner to isolate the fallback menu logic to a shared JS utility, but keeping them synchronized manually works for now and maintains resilience.

### Takeaway for Future AI Agents
- When completing tasks, make sure to update the status of the tasks in `1_Real_Unknown/kanban.md` using matching commit messages.

## 📅 2026-05-31: Stage 1 Cost Tracker Setup

### What went well
- Established a unified structure to track both system infrastructure costs and API token consumption in `1_Real_Unknown/costs.md`.
- Kept navigation fallbacks in sync so that the project menu operates reliably.

### Gaps & Challenges
- Estimates for Key Vault and container execution can fluctuate. Agents should update the log on every significant run/operation to prevent budget surprises.

## 📅 2026-05-31: Agent Git Rule & Error Resolution Update

### What went well
- Clarified the requirement for git error resolution across all core agent documentation (`agents.md`, `gemini.md`, `claude.md`, `copilot.md`, `kilocode.md`).
- Practiced granular commit-and-push cycles for each file modification.

### Gaps & Challenges
- None. Maintaining step-by-step git push commands helps identify remote changes or conflicts early.

## 📅 2026-05-31: Console Debugging & Debug Menu Sync Update

### What went well
- Added custom `debugLog` function to output descriptive messages into browser console when debug mode (`debug=true` cookie) is active.
- Documented Debug Menu synchronization rule across all agent personas to prevent stale menu links when markdown documents are added or updated.

### Gaps & Challenges
- Since debug console logs only print when the debug cookie is active, it protects console cleanliness for standard users while providing rich instrumentation for developers.

## 📅 2026-05-31: Architecture Setup & Sync Rules Update

### What went well
- Created a comprehensive `2_Environment/architecture.md` containing dynamic Mermaid charts showing system components (GitHub Pages, Cloudflare Workers, Fly.io, Azure Key Vault, GitHub Actions).
- Standardized rules in `agents.md` and agent profiles instructing teams to update `architecture.md` as soon as system configurations change.

### Gaps & Challenges
- None. Ensuring all components are mapped visually helps human stakeholders and subsequent AI agents maintain correct contextual orientation.

## 📅 2026-05-31: Kanban Maintenance Section Added

### What went well
- Appended the 7-stage folder structure maintenance checklist directly into `1_Real_Unknown/kanban.md` as requested.
- Tracked this update in the logs to maintain proper execution transparency.

### Gaps & Challenges
- None. Having this checklist helps ensure each stage directory is systematically maintained during development runs.

## 📅 2026-07-12: Smoke Test Runner, Menu Backfill & the 7→1 Sanity Loop

### What went well
- The SPEC-008 runner (`5_Symbols/toolbox/smoke_test.py`) proved its worth on its very first cloud run: it caught a real production bug (stage folder links 404 on GitHub Pages) that local checks could not see. The full error workflow was exercised end-to-end — GitHub Issue #1 → fix → error.log/fix.log → VERIFIED → issue closed.
- Making the runner template-adapted (driven by `navigation_config.json`, stdlib only) means every project bootstrapped from this template inherits working smoke tests with zero changes.
- Regenerating all 3 navigation sources from one script eliminated the manual 3-way sync problem that caused R-003; the runner now guards it automatically.

### Gaps & Challenges
- A parallel push race (R-001) occurred mid-cycle when `static.yml` landed on the remote — resolved with `git pull --rebase`, exactly as the documented mitigation prescribes. The mitigation works; keep pushes sequential.
- The deploy workflow (`static.yml`) still deploys unconditionally — wiring the smoke runner in as a gate is the single remaining step to close R-007.
- Lesson: local-only testing gave a false "all green" — the folder-link bug was only visible against the deployed site. Always run both modes, as the Test Agent rule requires.

## 📅 2026-07-12: Template Restructure — Moves, Placeholders, Skills, CI/CD Gate

### What went well
- All three file moves (`supabase/`, `prompts.md`, `markdown_renderer.html`) landed with zero broken links because the smoke runner validated every step — the renderer move (the risky one) worked first try by keeping `?file=` parameters root-relative and adding a single `../` fetch base.
- The CI/CD gate is now real: `static.yml` runs the smoke job before deploy, and the first gated pipeline went green in 26 seconds. Formula Agent owns the pipeline end to end.
- Template-reuse hardening: the GitHub edit URL now derives user/repo from the Pages URL, and SPEC-010 enumerates exactly which six values a consumer project replaces.

### Gaps & Challenges
- Blind search-and-replace on `prompts.md` mangled the folder-tree diagrams in the persona files — caught immediately and fixed. Lesson: path renames in prose need per-context review, not one regex.
- The Supabase CLI expects `supabase/` at the repo root; after the move, CLI commands need `--workdir 2_Environment` (documented in `4_Formula/database.md`). Moving conventional-location folders trades tidiness for tool friction — acceptable here, but worth flagging to consumers.

## 📅 2026-09-10: Agent Operating Rules (spec what you did + commit/push)

### What went well
- Put standing orders in `5_Symbols/rules/` next to coding/git/file rules so agents have one folder to load.
- RULE-001 closes the gap between "spec before code" and "record what was actually delivered" in Formula.
- RULE-002 restates commit-and-push as a numbered standing order instead of only a buried coordinator bullet.

### Gaps & Challenges
- Specs-before-code already existed; agents still skipped the after-work spec. A dedicated file with two numbered rules is easier to load than re-reading all of `agents.md`.

### Takeaway for Future AI Agents
- Load `5_Symbols/rules/agent_operating_rules.md` at session start. After work: write the spec in `4_Formula/specs.md`, then commit and push.

## 📅 2026-10-08: Harness Slice 1 — contract before runtime
- **Went well:** SPEC-014 + runbook + ADR-002 landed as docs only; nav-sync and smoke gate caught the new page automatically (11/11 green, 70 menu entries).
- **Gap it closed:** Confirmation-per-change and RULE-002 assumed a human in chat; ADR-002 gives bots a separate lane (confirm once on packet, branch + PR, human merges).
- **Next:** Slice 2 — one harness skill, proven on golden tasks TSK-032–034 before any `bot-ready` intake. Verifier widens before the bot does.

## 📅 2026-10-08: Harness Slice 2 — validator before runner
- **Went well:** A tiny ACCEPT/REFUSE script made the skill testable without a live runner; the report rode the nav-sync flow, proving golden-task-2 mechanics incidentally.
- **Boundary kept:** Dry-run evidence is not live proof — TSK-032–034 still need a real detached runner before `bot-ready` intake. Saying what a chat session cannot validate is part of the harness honesty.
- **Next:** Slice 3 — live golden runs, then widen the verifier before widening the bot.

## 📅 2026-10-08: Harness Slice 3 — the loop runs, humans merge
- **Went well:** Both goldens show real red→green history on real branches; the guard workflow turns today's lesson (PR body fields) into tomorrow's enforcement. Churn discipline (restoring the generated smoke report) kept both diffs reviewable.
- **Finding:** Thinking-gate writes need packet permission — added as guidance, validator hardening deferred so the gate never moves mid-test.
- **Remaining:** You merge PR #3 then PR #4. After both are green, `bot-ready` intake opens and the harness is fully operational.

## 📅 2026-10-08: Harness complete — contract, skill, proof, enforcement, merge
- **What worked:** Slicing (contract → skill → live proof) kept every step reviewable; red-first commits made the gate's value visible instead of asserted; the guard workflow turns the PR-body convention into CI enforcement, and it validated PR #3 itself.
- **Process note:** PR #4 carried no CI (guard merges with #3) — mergeable-CLEAN + local green on its exact tree + post-merge main gate covered it. A future `bot-ready` flow should prefer runners that trigger the guard before merge.
- **Harness status:** OPERATIONAL. Packet → validator → bot/* branch → smoke gate → PR → human merge → guard enforces. Remaining: first detached runner (nightly schedule) as final proof.

## 📅 2026-10-15: Final Persona Consolidation — kilocode.md into agents.md
- **What worked:** Consolidating `kilocode.md` directly into `agents.md` leaves `agents.md` as the single universal coordinator and consolidated persona guide for Claude, Gemini, GitHub Copilot, and Kilo Code.
- **Root cleanliness:** With `claude.md`, `gemini.md`, `copilot.md`, and now `kilocode.md` consolidated, the repository root has zero redundant persona files and fully respects `RULE-005`.

## 2026-12-01 — Retrospective: Framework vs. Product Surface (TSK-057)
- Hiding framework links in the menu (SPEC-021) was not enough: page *content* leaked the framework too. Check the page body, not only navigation, when enforcing product/framework separation.
- Merging a branch can break RULE-005; run the smoke test immediately after every merge.

## 2026-12-01 — Retrospective: Stage Notes (TSK-058)
- Check the backend exists before reusing a UI pattern: master_review calls `/api/master-review/save`, which nothing in the repo serves.
- Signed-in access to a storage account (it can list containers) does not mean data access (it can't read or write blobs). Check the data role, not just the sign-in.
