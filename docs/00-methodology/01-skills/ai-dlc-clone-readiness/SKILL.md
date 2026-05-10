---
name: ai-dlc-clone-readiness
description: Use immediately after cloning the AI-DLC template to prepare a clean project baseline by classifying template-maintenance history, resetting or archiving clone-irrelevant artifacts, replacing project identity placeholders, preserving reusable templates, and handing off to setup validation with explicit human approval.
---

# AI-DLC Clone Readiness

Use this skill immediately after cloning the AI-DLC template for a real project. Its job is to turn the template repository into a clean project baseline before normal setup, Inception, Construction, or Operations work begins.

This skill is intentionally conservative. It must not delete template-maintenance history, archive files, plans, session logs, placeholder code, or generated artifacts unless the human explicitly approves the exact cleanup action.

## Inputs / Preconditions

- Freshly cloned AI-DLC template repository
- Project name
- Draft project intent
- Desired repository name or runtime structure, if known
- Human preference for template-maintenance history:
  - Keep in place
  - Archive inside the project
  - Delete after explicit approval
  - Defer cleanup
- Human preference for active session logs:
  - Reset to README only
  - Archive old logs and start new log
  - Keep existing logs as context
- Approval to begin clone-readiness planning

## Workflow

1. Confirm this is a cloned template being prepared for a new project, not the canonical template repository being maintained.
2. Confirm project name, draft intent, repository name, and whether placeholders should be replaced now or deferred.
3. Create a checkbox clone-readiness plan in `docs/02-construction/02-design-plan/clone_readiness_plan.md`.
4. Request explicit human approval before execution.
5. Inventory clone-specific cleanup candidates:
   - Template-maintenance plans in `docs/02-construction/02-design-plan/`
   - Template audit or fix reports
   - Template-maintenance session logs in `session-logs/`
   - Archived template-maintenance history under `docs/00-methodology/archive/`
   - Placeholder source and test files
   - Root project identity files such as `README.md`, `AGENTS.md`, `PROJECT_STATUS.md`, and `TEMPLATE_CHECKLIST.md`
6. Classify every cleanup candidate as one of:
   - `Keep` - needed by the new project
   - `Replace` - update with project-specific values
   - `Archive` - preserve as historical context but remove from active workflow
   - `Reset` - restore to clean project-start state
   - `Delete after approval` - remove only after explicit human approval for the exact path
   - `Defer` - leave unchanged and record why
7. Preserve reusable templates and active methodology references unless the human explicitly approves a template change.
8. Replace approved project identity placeholders such as `<PROJECT_NAME>` and `<INTENT>` in active project identity files and generated project artifacts.
9. Do not replace placeholders inside reusable `*_TEMPLATE.md` files, `docs/00-methodology/archive/`, or `docs/00-methodology/01-skills/legacy-prompts/`.
10. Reset `PROJECT_STATUS.md` for the new project baseline, including current phase, next steps, known blockers, and clone-readiness decisions.
11. Reset or archive active session logs according to the approved plan. If logs are reset, keep `session-logs/README.md` and create a new clone-readiness session log.
12. Handle template-maintenance plans and reports according to the approved classification.
13. Check git readiness with `git status` and `git log --oneline -10` when available. If `.git/` is unavailable, document git as unavailable and continue.
14. Create or update `docs/00-methodology/setup_validation.md` using `docs/00-methodology/setup_validation_TEMPLATE.md`.
15. Confirm that the project is ready for `ai-dlc-setup` or identify blockers before moving forward.
16. Write a session log in `session-logs/` with `Skills Used`, cleanup decisions, changed paths, deferred items, and next steps.

## Cleanup Guidance

Default behavior:

- Archive before deleting.
- Preserve reusable templates.
- Preserve methodology references.
- Preserve archive history in the canonical template repository.
- For a real project clone, remove template-maintenance artifacts from active workflow by archiving or deleting them only after approval.
- Never treat archived template-maintenance logs as active project guidance.

Potential cleanup candidates:

| Area | Typical Default | Notes |
|------|-----------------|-------|
| `docs/02-construction/02-design-plan/*template*review*` or fix plans | Archive or delete after approval | Template-maintenance plans are usually irrelevant to a new project. |
| `docs/02-construction/02-design-plan/clone_readiness_plan.md` | Keep | This becomes the record of clone preparation. |
| `session-logs/*.md` except `README.md` | Archive or reset | New projects usually start with a fresh session history. |
| `docs/00-methodology/archive/template-maintenance/` | Keep or delete after approval | Keep in canonical template; optional cleanup in a project clone. |
| `PROJECT_STATUS.md` | Replace/reset | Should reflect the new project, not template maintenance. |
| `README.md` | Replace | Should introduce the new project. |
| `AGENTS.md` | Replace placeholders only | Keep AI-DLC operating rules unless a human approves process changes. |
| `src/placeholder_app.py` and `tests/test_placeholder.py` | Keep until runtime is approved, or replace after approval | Do not invent production runtime structure silently. |
| Reusable `*_TEMPLATE.md` files | Keep | These are part of the AI-DLC method. |

## Outputs

- `docs/02-construction/02-design-plan/clone_readiness_plan.md`
- Updated project identity files, when approved
- Cleaned, archived, reset, or deferred template-maintenance artifacts, according to the approved plan
- `docs/00-methodology/setup_validation.md`
- Updated `PROJECT_STATUS.md`
- Session log in `session-logs/`

## Exit Criteria

- Project name and draft intent are recorded or explicitly deferred.
- Cleanup candidates are inventoried and classified.
- No deletion occurred without explicit path-level human approval.
- Reusable templates are preserved.
- Active project files no longer point to template-maintenance work as current project guidance, unless intentionally deferred.
- `PROJECT_STATUS.md` reflects the new project baseline.
- Git readiness is checked or documented as unavailable.
- Setup validation is created or updated.
- A session log records `ai-dlc-clone-readiness` under `Skills Used`.
- The next step is stated: usually `ai-dlc-setup`, Inception, or additional clone cleanup.

## Approval Gate

- Do not execute beyond planning until the human approves.
- Ask before deleting, moving, or resetting any file or folder.
- Ask before replacing project identity placeholders when the project name or intent is uncertain.
- Ask before changing reusable templates, methodology references, skills, or lifecycle folder structure.
- Execute one checkbox at a time.
- Mark each checkbox complete after finishing it.
- Do not rewrite previously approved or completed plans except for append-only addenda or explicitly approved follow-up plans.
- Treat prior approved plans as historical evidence, not current-state documents.
- During execution, update only checkbox status and append execution notes, verification results, blockers, or addendum references.
- Placeholder audits and cleanup passes must distinguish active project debt from historical approved plan records.

## Copy/Paste Prompt For Fresh Clones

Use this prompt in a freshly cloned AI-DLC template:

```text
Use the `ai-dlc-clone-readiness` skill.

Prepare this freshly cloned AI-DLC template for a real project.

Project name: <PROJECT_NAME>
Draft intent: <INTENT>

First create `docs/02-construction/02-design-plan/clone_readiness_plan.md` with checkboxes. Do not execute cleanup until I approve the plan.

In the plan, inventory template-maintenance artifacts, active session logs, archive history, placeholder source/tests, and project identity files. Classify each cleanup candidate as Keep, Replace, Archive, Reset, Delete after approval, or Defer.

Default to archiving instead of deleting. Do not delete, move, or reset files unless I explicitly approve the exact action. Preserve reusable `*_TEMPLATE.md` files and active AI-DLC methodology references. Do not replace placeholders inside reusable templates, archive files, or legacy prompts.

After I approve the plan, execute one checkbox at a time, mark each checkbox complete, update `PROJECT_STATUS.md`, create or update `docs/00-methodology/setup_validation.md`, and write a session log in `session-logs/` with `Skills Used`.
```
