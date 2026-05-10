# Approved Plan Integrity Governance Plan

**Date:** 2026-05-07  
**Agent:** codex  
**Selected Skill:** `ai-dlc-setup`  
**Approval Status:** Approved by human on 2026-05-07  

## Context

The template currently enforces plan-first and approval-gated execution in `AGENTS.md`, the local AI-DLC skills, the setup validation template, the quality gate checklist, and the design plan template. The missing governance distinction is that an approved plan becomes decision history, while `PROJECT_STATUS.md`, setup validation reports, and session logs represent current state.

The requested abstraction is:

- approved plans are immutable decision records after approval and execution start;
- current-state corrections belong in current plans, status files, setup validation, session logs, addenda, or follow-up plans;
- later workflows must not rewrite prior approved plans to make them match newer project state;
- placeholder audits must classify historical approved plans separately from active project debt.

## Inputs Reviewed

- `ai-dlc-paper.md`
- `PROJECT_STATUS.md`
- `session-logs/20260507_0120_codex_skill-pack-denumber.md`
- `docs/02-construction/02-design-plan/skill_pack_denumber_plan.md`
- `docs/00-methodology/skill_to_artifact_map.md`
- `docs/00-methodology/01-skills/ai-dlc-setup/SKILL.md`
- `AGENTS.md`
- `docs/00-methodology/setup_validation_TEMPLATE.md`
- `docs/00-methodology/quality_gate_checklist.md`
- `docs/02-construction/02-design-plan/design_plan_TEMPLATE.md`

## Repository Baseline

- Git is available.
- Recent commits reviewed with `git log --oneline -10`.
- Working tree is already dirty with many unrelated template-maintenance changes. This plan will treat pre-existing changes as outside scope and will not revert them.

## Requirements Summary

- Add `Approved Plan Integrity` as a non-negotiable governance rule in `AGENTS.md`.
- Clarify that plan immutability means semantic integrity plus append-only execution/verification trail, not a ban on checkbox status updates.
- Add matching Approval Gate guidance to active AI-DLC skill files.
- Update setup validation placeholder audit so historical approved plans are classified separately and are not blockers by default.
- Update quality gates to catch semantic rewrites of prior approved plans.
- Update the construction design plan template with a `Plan Integrity` note.
- Keep all changes documentation-only and template-consistent.

## Acceptance Criteria

- `AGENTS.md` includes an `Approved Plan Integrity` core rule that protects original context, decisions, scope, and approval rationale after approval and execution start.
- Active `docs/00-methodology/01-skills/ai-dlc-*/SKILL.md` files include Approval Gate guidance that treats prior approved or completed plans as historical evidence, allows append-only addenda, and distinguishes plan records from current state.
- `docs/00-methodology/setup_validation_TEMPLATE.md` includes placeholder categories for:
  - Active project identity issue
  - Reusable template placeholder
  - Skill/example placeholder
  - Historical approved plan record
  - Archive/history placeholder
- `docs/00-methodology/setup_validation_TEMPLATE.md` states that historical approved plan records are not blockers unless a follow-up plan or explicitly approved addendum is needed.
- `docs/00-methodology/quality_gate_checklist.md` includes checks that previously approved plans were not semantically rewritten and corrections were recorded as addenda or follow-up plans.
- `docs/02-construction/02-design-plan/design_plan_TEMPLATE.md` includes a `Plan Integrity` section explaining the execution contract and append-only update rules.
- `PROJECT_STATUS.md` and the session log are updated after execution to record the governance change.

## Plan

- [x] Add `Approved Plan Integrity` to `AGENTS.md` under Core Rules.
- [x] Add plan-integrity Approval Gate wording to active `ai-dlc-*` skill files, using one consistent formulation across workflows.
- [x] Update `docs/00-methodology/setup_validation_TEMPLATE.md` placeholder audit to classify findings and mark historical approved plan records as non-blocking by default.
- [x] Update `docs/00-methodology/quality_gate_checklist.md` with approved-plan semantic integrity checks.
- [x] Add a `Plan Integrity` section to `docs/02-construction/02-design-plan/design_plan_TEMPLATE.md`.
- [x] Review related methodology references, especially `docs/00-methodology/skill_to_artifact_map.md`, and update only if needed for consistency.
- [ ] Verify the wording with targeted searches for `Approved Plan Integrity`, `Historical approved plan record`, and `semantically rewritten`.
- [ ] Update `PROJECT_STATUS.md` and create a session log entry with `Skills Used`.

## Risks And Mitigations

| Risk | Mitigation |
|------|------------|
| Over-hardening plan immutability could block normal execution updates. | Use wording that allows checkbox status updates plus appended execution notes, verification results, blockers, and addendum references. |
| Updating only setup and clone-readiness skills could leave later lifecycle skills free to rewrite historical plans. | Add the Approval Gate rule to all active `ai-dlc-*` skill files. |
| Placeholder audits could still flag old approved plans as current project debt. | Add explicit placeholder classification and non-blocking treatment for historical approved plan records. |
| Existing dirty working tree could be mixed with this change. | Keep edits scoped to named governance/template files and do not revert unrelated changes. |

## Verification Steps

- Run targeted search for the new governance phrases across active docs and skills.
- Confirm active skill files, not `legacy-prompts/`, received the Approval Gate update.
- Confirm setup validation placeholder categories are present.
- Confirm quality gate checks are present.
- Confirm the design plan template contains the `Plan Integrity` section.
- Review `git diff --` for only the planned files touched by this work.

## Clarifications Needed

| ID | Question | Owner | Status |
|----|----------|-------|--------|
| Q-001 | Should the plan-integrity rule be applied to every active `ai-dlc-*` skill, not only setup and clone-readiness? The proposed plan assumes yes for consistency. | Human | Pending approval |

## Execution Notes

- Do not execute this plan until human approval is recorded.
- After approval, execute one checkbox at a time.
- During execution, update only checkbox status and append execution or verification notes.
- Do not rewrite this plan's original context, decisions, scope, or approval rationale after approval and execution start.
- 2026-05-07: Human approved this plan and execution started.
- 2026-05-07: Added `Approved Plan Integrity` as Core Rule 6 in `AGENTS.md`.
- 2026-05-07: Added consistent plan-integrity Approval Gate wording to every active `ai-dlc-*` skill file.
- 2026-05-07: Updated setup validation placeholder audit categories and non-blocking treatment for historical approved plan records.
- 2026-05-07: Added quality gates for semantic plan integrity, addendum/follow-up corrections, and placeholder classification.
- 2026-05-07: Added a `Plan Integrity` section to the design plan template.
- 2026-05-07: Updated the skill-to-artifact map Core Rules to distinguish approved plans from current-state artifacts.
