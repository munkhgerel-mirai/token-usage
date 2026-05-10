# Clone Readiness Skill Plan

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Phase:** Construction / Template Maintenance  
**Scope:** Create a new first-class approval-gated clone-readiness skill and align the existing skill pack so a freshly cloned template can be prepared for real project development before normal setup, Inception, or Construction work begins.

## Inputs Reviewed During Session Start

- `ai-dlc-paper.md`
- `PROJECT_STATUS.md`
- Latest active session log: `session-logs/20260504_1506_codex_template-findings-3-6-fix.md`
- Active setup skill before the later denumbering work: setup skill at the previous first catalog position; current target path is `docs/00-methodology/01-skills/ai-dlc-setup/SKILL.md`
- Active skill pack README: `docs/00-methodology/01-skills/README.md`
- Active skill-to-artifact map: `docs/00-methodology/skill_to_artifact_map.md`
- Git readiness: unavailable; `git status` and `git log --oneline -10` failed because this folder is not detected as a git repository.

## Skills Used For Planning

- `ai-dlc-setup` - Used because this work extends setup/readiness behavior for cloned project initialization.

## Approval Status

Approved by human on 2026-05-04.

## Recommendation

Create a new skill, not only a prompt:

- **Skill name:** `ai-dlc-clone-readiness`
- **Location:** `docs/00-methodology/01-skills/ai-dlc-clone-readiness/SKILL.md`
- **Primary plan artifact:** `docs/02-construction/02-design-plan/clone_readiness_plan.md`
- **Primary output:** `docs/00-methodology/setup_validation.md` and updated project baseline files

Reason: clone cleanup can delete or move files, reset logs, and replace identity placeholders, so it needs a repeatable approval-gated workflow with explicit human decisions.

## Plan

- [x] Align existing skill folders with the active `ai-dlc-*` skill names, preserving each `SKILL.md` content before targeted reference updates.
- [x] Create `docs/00-methodology/01-skills/ai-dlc-clone-readiness/SKILL.md` with inputs, workflow, cleanup classification rules, approval gates, outputs, and exit criteria.
- [x] Define safe cleanup categories in the skill: keep, replace, archive, delete after approval, reset, and defer.
- [x] Include required clone-readiness decisions: project name, intent, whether to preserve template-maintenance history, whether to reset session logs, whether to remove template audit/fix plans, whether to keep archive history, and whether to replace placeholder code/tests.
- [x] Add a generated prompt section inside the skill for humans who want to copy/paste a one-shot prompt into a fresh cloned repo.
- [x] Update `docs/00-methodology/01-skills/README.md` to list the skill pack using `ai-dlc-*` names.
- [x] Update `docs/00-methodology/skill_to_artifact_map.md` to map `ai-dlc-clone-readiness` and adjust skill path references.
- [x] Update `docs/00-methodology/setup_validation_TEMPLATE.md` and `docs/00-methodology/quality_gate_checklist.md` so the new skill is expected, all skill paths use active names, and clone cleanup is quality-gated.
- [x] Update active docs that mention old skill folder paths, including `TEMPLATE_CHECKLIST.md`, `PROJECT_STATUS.md`, and relevant skill/readme references.
- [x] Run focused text checks to confirm the new skill is discoverable, mapped, and no active references still point to old numbered skill paths.
- [x] Update `PROJECT_STATUS.md` and write a session log under `session-logs/`.

## Out Of Scope

- Actually cleaning this template repository's current audit plans, archive files, session logs, or status history.
- Deleting files from this repository.
- Replacing `<PROJECT_NAME>` or `<INTENT>` in the template itself.
- Running destructive commands.
- Renaming non-skill lifecycle artifacts.

## Clarifications Needed

| ID | Question | Owner | Status |
|----|----------|-------|--------|
| Q-001 | Should the skill default to archiving template-maintenance artifacts instead of deleting them when preparing a cloned project? | Human | Recommended: archive by default, delete only with explicit human approval. |
| Q-002 | Should `clone-readiness` become the first skill in the active AI-DLC skill pack and existing skills shift accordingly? | Human | Answered: yes. |

## Execution Notes

- Do not execute beyond this plan until the human approves.
- Execute one checkbox at a time.
- Mark each checkbox complete after finishing it.
- Treat deletion or history removal as destructive and require explicit human approval inside the new skill.
