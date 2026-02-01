# <PROJECT_NAME> - AI-DLC Agent Guide

## Purpose

This file defines how AI agents and humans collaborate on this project using the **AI-Driven Development Lifecycle (AI-DLC)**.

---

## Core Rules (Non-Negotiable)

1. **Plan First**
   - Always create a written plan with checkboxes before doing work.
   - Plans must be stored in the correct phase folder (see below).

2. **Approval Gate**
   - Do not execute work until a human explicitly approves the plan.
   - If approval is not granted, stop and wait.

3. **Step-by-Step Execution**
   - Execute one checkbox at a time.
   - Mark each checkbox as complete when done.

4. **Artifact Discipline**
   - All outputs must be stored under `docs/` in the correct phase folder.
   - Do not move or rename existing artifacts without explicit approval.

5. **No Silent Decisions**
   - If requirements are unclear, ask clarifying questions and document answers.

---

## Where Plans Live

- Inception: `docs/01-inception/99-plans/`
- Construction: `docs/02-construction/02-design-plan/`
- Operations: `docs/03-operations/01-deployment/` or `docs/03-operations/02-observability/`

---

## Session Start Checklist (Do Every Session)

1. Read `ai-dlc-paper.md`
2. Read `PROJECT_STATUS.md`
3. Read the latest session log in `session-logs/`
4. Review the latest artifacts in the active phase folder
5. Choose the most appropriate prompt from `docs/00-methodology/01-prompts/`
6. Create a plan with checkboxes and request approval

These steps are mandatory and should be performed automatically at the start of every session.

Always choose the most appropriate prompt from `docs/00-methodology/01-prompts/` for the current situation; do not invent a new workflow unless a prompt is missing.

Whenever a prompt is used, append it to `docs/00-methodology/01-prompts/prompts.md` with the date and a short label.

---

## Session End Checklist (Do Every Session)

1. Update all necessary documents and `PROJECT_STATUS.md`
2. Write a session log in `session-logs/`

These steps are mandatory and should be performed automatically at the end of every session.

---

## Session Logs

Maintain a session log at the end of each working session.

- **Location:** `session-logs/`
- **Filename format:** `YYYYMMDD_HHMM_agent-name_short-summary.md`
- **Example:** `20260201_0930_codex_inception-plan.md`
- **Required contents:**
  - Duration
  - Summary of work completed
  - Decisions made
  - Next steps


---

## Placeholders

Replace any placeholders such as:
- `<PROJECT_NAME>`
- `<INTENT>`
- `<UNIT_NAME>`
- `<DOMAIN_ENTITY>`

---

## Minimal Code

This template includes only placeholders in `src/` and `tests/`. Do not treat them as production code.

---

## Git Usage (Clear and Deliberate)

Use git to keep changes small, reviewable, and traceable.

**Before starting work:**
1. `git status` to confirm a clean baseline
2. `git log --oneline -10` to understand recent context

**During work:**
- Use `git add <files>` to stage only the files for the current logical unit
- Commit after completing a logical unit (plan step, artifact set, or feature slice)
- Avoid mixing unrelated changes in a single commit
- Prefer descriptive, concise commit messages

**After each logical unit (recommended):**
1. `git add <files>` (stage only the relevant changes)
2. `git commit -m "docs: <summary>"` (or other appropriate type)

**Pushing (timing):**
- Push after a meaningful milestone or at least once per session
- Always push after updating session logs and `PROJECT_STATUS.md`
```
git push
```

**Before ending a session:**
1. `git status` to review changes
2. Ensure documentation and `PROJECT_STATUS.md` are updated
3. Create the session log, then commit it
4. Push commits to the remote

**Commit message format (suggested):**
```
<type>: <short summary>

- key changes (if needed)
```

**Common types:** `docs`, `feat`, `fix`, `refactor`, `test`, `chore`

**Attribution (commits + code comments):**
- Commits must clearly state who performed the work: **agent** or **developer** name.
- If git author is not the human, add a footer line in the commit message:
  - `Authored-By: <name>` (agent or developer)
- If you leave a code comment for future context, tag it with the author name:
  - Example: `# Note (codex): rationale here`
