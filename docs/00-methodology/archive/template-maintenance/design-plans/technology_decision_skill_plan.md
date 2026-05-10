# Technology Decision Skill Plan

**Date:** 2026-05-04  
**Agent:** codex  
**Scope:** Add a new `ai-dlc-technology-decision` skill to formalize technology selection and ADR entries.

---

## Skills Used For Planning

- `skill-creator` - Used because this work creates a new reusable AI-DLC skill.

---

## Goal

Create a technology decision skill that helps agents and humans choose databases, frameworks, programming languages, cloud services, dependencies, integration technologies, and other platform choices through explicit trade-off analysis and approval-gated ADR entries.

---

## Proposed Files

- `docs/00-methodology/01-skills/09-technology-decision/SKILL.md`
- `docs/02-construction/01-architecture/technology_decisions_TEMPLATE.md`
- Update `docs/00-methodology/01-skills/README.md`
- Update `docs/00-methodology/setup_validation_TEMPLATE.md`
- Update `docs/00-methodology/skill_to_artifact_map.md`
- Optionally update `docs/00-methodology/quality_gate_checklist.md`

---

## Execution Plan

- [x] Create `docs/00-methodology/01-skills/09-technology-decision/`.
- [x] Add `SKILL.md` with frontmatter, workflow, decision guidance, ADR entry guidance, outputs, exit criteria, and approval gate.
- [x] Add `technology_decisions_TEMPLATE.md` under `docs/02-construction/01-architecture/`.
- [x] Update `docs/00-methodology/01-skills/README.md` to list the new skill.
- [x] Update `docs/00-methodology/setup_validation_TEMPLATE.md` to validate the new skill.
- [x] Update `docs/00-methodology/skill_to_artifact_map.md` to include the new skill.
- [x] Update `docs/00-methodology/quality_gate_checklist.md` if needed.
- [x] Run consistency checks for skill naming, output paths, references, and table formatting.
- [x] Archive this template-maintenance plan and write a session log under `docs/00-methodology/archive/template-maintenance/`.

---

## Proposed Skill Content

The skill should include:

- Inputs / preconditions:
  - Approved intent, Units, NFRs, risks, domain design, logical design, brownfield discovery, or explicit decision request.
- Workflow:
  - Confirm decision scope.
  - Create `technology_decision_plan.md`.
  - Request approval before analysis.
  - Identify decision drivers.
  - Compare candidate options.
  - Document trade-offs, risks, reversibility, cost, security, compliance, operability, and team fit.
  - Record decisions as ADR entries.
  - Request human approval before decisions become binding.
- Outputs:
  - `docs/02-construction/02-design-plan/technology_decision_plan.md`
  - `docs/02-construction/01-architecture/technology_decisions.md`
- Approval gate:
  - Do not install dependencies, change runtime structure, commit to cloud services, or alter implementation until decisions are approved.

---

## Approval Status

Approved by the human before creating or editing skill files.

---

## Session Start Notes

- `PROJECT_STATUS.md` remains clone-clean at `SETUP / NOT STARTED`.
- `session-logs/` active folder contains only its README.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.

---

## Consistency Check Results

- Confirmed `09-technology-decision/SKILL.md` exists.
- Confirmed `technology_decisions_TEMPLATE.md` exists under `docs/02-construction/01-architecture/`.
- Confirmed skill pack README, setup validation template, skill-to-artifact map, quality gate checklist, and architecture README reference the new skill/template.
- Checked active methodology/construction/root files for old `01-prompts`, `prompts.md`, `session_log.md`, and `01-skills/skills.md` references; no matches found outside excluded archive/legacy paths.
- Checked the new skill/template/reference updates for table-breaking pipe placeholders; no matches found.
- Attempted `quick_validate.py`; execution failed because the local validator dependency `yaml` is unavailable.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.
