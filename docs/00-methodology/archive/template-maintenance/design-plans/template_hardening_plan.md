# Template Hardening Plan

**Date:** 2026-05-03  
**Agent:** codex  
**Scope:** Fix the reported AI-DLC template findings so the repository is internally consistent, clone-clean, and easier for new projects and agents to use safely.

---

## Skills Used For Planning

- `ai-dlc-setup` - Used because this is a template readiness, artifact discipline, placeholder, git-readiness, and setup-rule repair task.
- `skill-creator` - Used because several fixes update AI-DLC skill files and must keep skills concise, reusable, and focused.

---

## Session Start Findings

- Read `ai-dlc-paper.md`.
- Read `PROJECT_STATUS.md`.
- Read latest session log: `session-logs/20260503_1348_codex_skill-log-consolidation.md`.
- Reviewed `AGENTS.md`, `README.md`, `TEMPLATE_CHECKLIST.md`, current setup/code-generation skills, and the Inception/Units templates.
- Listed all `*_TEMPLATE.md` files.
- Attempted `git status` and `git log --oneline -10`; both failed because this directory is not currently detected as a git repository.

---

## Finding Explanations And Fix Approach

### 1. High - Approval Order Is Contradictory

**What is wrong:** `README.md` says `agent proposes -> human validates -> agent executes -> human approves`, which allows approval after execution. `AGENTS.md` says approval must happen before execution.

**Why it matters:** New users and agents can learn the wrong order and execute changes before the approval gate. That breaks the main safety rule of AI-DLC.

**Fix:** Update `README.md` to say: `agent proposes plan -> human approves -> agent executes one checkbox at a time -> human validates outputs`.

### 2. High - Old Prompt Path Remains In Clone Checklist

**What is wrong:** `TEMPLATE_CHECKLIST.md` still points to `docs/00-methodology/01-prompts/`, but the active workflow catalog is `docs/00-methodology/01-skills/`.

**Why it matters:** A new user following the checklist will open a broken or obsolete path.

**Fix:** Replace prompt-pack wording with skill-pack wording and point to `docs/00-methodology/01-skills/`.

### 3. High - Templates Are Weaker Than Improved Skills

**What is wrong:** Improved skills require richer artifacts than some templates currently capture. For example, the Inception skill requires Story ID, business value, dependencies/assumptions, and testable criteria, while `user_stories_TEMPLATE.md` is too thin. The same pattern affects NFRs, Units, and Bolts.

**Why it matters:** Agents may follow the template and produce lower-quality artifacts even though the skill asks for stronger structure.

**Fix:** Align all active templates with current skill quality guidance, starting with user stories, NFRs, risks, Units, Bolts, domain design, logical/architecture/code/deployment/observability where applicable.

### 4. Medium - Plan Locations Conflict

**What is wrong:** `AGENTS.md` says Construction plans live in `docs/02-construction/02-design-plan/`, but code generation currently writes its plan under `docs/02-construction/04-code-generation/`.

**Why it matters:** Plan files become scattered across output folders, making plan audit harder. Setup plans under construction are acceptable only if methodology/setup work is treated as construction-level template maintenance, but the rule should say that explicitly.

**Fix:** Normalize plan locations:

- Inception plans stay in `docs/01-inception/99-plans/`.
- Construction plans, including domain, logical, code-generation, setup/template-maintenance, stay in `docs/02-construction/02-design-plan/`.
- Operations plans stay in the relevant operations folder.

Then update `05-code-generation/SKILL.md` outputs from `04-code-generation/code_generation_plan.md` to `02-design-plan/code_generation_plan.md`, and clarify setup/template-maintenance plan placement in `AGENTS.md` and `00-setup/SKILL.md`.

### 5. Medium - Template Is No Longer Clone-Clean

**What is wrong:** `PROJECT_STATUS.md` says this template repository is already `SETUP / COMPLETE` and records migration history. A newly cloned project would inherit old template-maintenance status.

**Why it matters:** New projects should start with neutral placeholder status, not completed status from the template-maintenance session.

**Fix:** Reset `PROJECT_STATUS.md` to clone-clean placeholder/default status:

- Project goal uses `<PROJECT_NAME>` / `<INTENT>`.
- Phase starts at `SETUP`.
- Status starts at `NOT STARTED`.
- Recent decisions are empty or marked `None yet`.
- Risks/blockers focus on placeholders and setup validation.

### 6. Medium - Session-Specific Logs And Plan Artifacts Are In The Active Template

**What is wrong:** `AGENTS.md` requires reading the latest session log. Current `session-logs/` contains template-maintenance logs, so a new cloned project would start from old maintenance context.

**Why it matters:** Agents may follow irrelevant migration history instead of the new project's actual current state.

**Fix:** Treat this repo as a clean distributable template. Archive template-maintenance session logs and migration/improvement plans outside active workflow locations under `docs/00-methodology/archive/template-maintenance/`, and leave only `session-logs/README.md` in active `session-logs/`.

### 7. Medium - Git Workflow Is Required But Unavailable

**What is wrong:** `AGENTS.md` requires `git status` and `git log`, but this directory is not currently detected as a git repository.

**Why it matters:** Agents get a mandatory instruction they cannot satisfy in copied or non-git environments.

**Fix:** Change git guidance from unconditional to conditional:

- If `.git/` exists, run git checks.
- If not, document git as unavailable in the setup/session log and continue without blocking non-git template usage.

## Execution Plan

- [x] Fix `README.md` approval order and `TEMPLATE_CHECKLIST.md` skill-pack path.
- [x] Align Inception templates with improved skills: user stories, NFRs, risks, intent clarification.
- [x] Align Units and Bolts templates with improved `ai-dlc-units`.
- [x] Align Construction and Operations templates with current skills and traceability expectations.
- [x] Normalize plan output locations in `AGENTS.md`, `00-setup/SKILL.md`, and `05-code-generation/SKILL.md`.
- [x] Reset `PROJECT_STATUS.md` to clone-clean template defaults.
- [x] Archive template-maintenance session logs and improvement/migration plans outside active `session-logs/` and active phase plan folders.
- [x] Adjust git guidance so git checks are required only when a git repository is available.
- [x] Run final reference checks for old prompt paths, wrong plan paths, stale status, and active maintenance logs.
- [x] Write the final session log with `Skills Used`, decisions, verification results, and next steps.

---

## Approval Status

Pending human approval before execution.

---

## Expected Final State

- Approval order is consistent across README and AGENTS.
- Active checklist points to `docs/00-methodology/01-skills/`.
- Templates are strong enough to satisfy current skills.
- Plan files have consistent phase locations.
- New clones start with neutral template status.
- Active `session-logs/` no longer contains template-maintenance context.
- Git instructions work in both git and non-git folders.

---

## Final Check Results

- Scoped active-reference search found no stale `01-prompts` path, no old `code_generation_plan.md` location, no stale completed status, and no active maintenance session log names outside archive or legacy prompt history.
- `session-logs/` contains only `README.md`.
- `docs/02-construction/02-design-plan/` contains only `README.md` and `design_plan_TEMPLATE.md`.
- Active code-generation skill now writes plans to `docs/02-construction/02-design-plan/code_generation_plan.md`.
- `PROJECT_STATUS.md` is clone-clean with `<PROJECT_NAME>`, `<INTENT>`, `SETUP`, and `NOT STARTED`.
- Final template-maintenance session log was written to `docs/00-methodology/archive/template-maintenance/session-logs/20260503_1416_codex_template-hardening.md`.
