# Brownfield Discovery Skill Plan

**Date:** 2026-05-04  
**Agent:** codex  
**Scope:** Add a new `ai-dlc-brownfield-discovery` skill to the AI-DLC template.

---

## Skills Used For Planning

- `skill-creator` - Used because this work creates a new reusable skill.

---

## Goal

Create a brownfield discovery skill for existing codebases. The skill should help an agent inspect a current system before Inception, Domain Design, Logical Design, or Code Generation so the AI-DLC artifacts are grounded in real code, dependencies, architecture, and risks.

---

## Proposed Files

- `docs/00-methodology/01-skills/08-brownfield-discovery/SKILL.md`
- Update `docs/00-methodology/01-skills/README.md`
- Optionally add `docs/02-construction/01-architecture/brownfield_discovery_TEMPLATE.md`

---

## Execution Plan

- [x] Create `docs/00-methodology/01-skills/08-brownfield-discovery/`.
- [x] Add `SKILL.md` with concise frontmatter, workflow, quality guidance, outputs, exit criteria, and approval gate.
- [x] Update `docs/00-methodology/01-skills/README.md` to include the new skill.
- [x] Decide whether to add `brownfield_discovery_TEMPLATE.md` for consistent discovery reports.
- [x] If approved, add `brownfield_discovery_TEMPLATE.md` under `docs/02-construction/01-architecture/`.
- [x] Run consistency checks for skill naming, output paths, and references.
- [x] Update the plan checkboxes as each step completes.
- [x] Write or archive a session log according to the template-maintenance logging rule.

---

## Approval Status

Approved by the human before creating or editing skill files.

---

## Proposed Skill Content Summary

The proposed skill should include:

- Purpose and trigger context
- Inputs / preconditions
- Workflow
- Discovery guidance
- Outputs
- Exit criteria
- Approval gate

Detailed explanation will be provided before implementation.

---

## Consistency Check Results

- Confirmed `08-brownfield-discovery/SKILL.md` exists.
- Confirmed `docs/00-methodology/01-skills/README.md` references the new skill.
- Confirmed `docs/00-methodology/setup_validation_TEMPLATE.md` includes the new skill in skill pack validation.
- Confirmed `brownfield_discovery_TEMPLATE.md` exists under `docs/02-construction/01-architecture/`.
- Confirmed the new skill references `brownfield_discovery_plan.md`, `brownfield_discovery.md`, and `brownfield_discovery_TEMPLATE.md`.
- Attempted `quick_validate.py`; direct execution failed due file permission, and `python3` execution failed because the local validator dependency `yaml` is unavailable.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.
