# Template Review Follow-Up Plan

**Date:** 2026-05-03  
**Agent:** codex  
**Scope:** Apply the approved follow-up review findings while preserving the current User Stories naming and excluding test tooling changes.

---

## Skills Used For Planning

- `skill-creator` - Used because the work updates active skill guidance and skill-aligned templates.
- `ai-dlc-setup` - Used as the local AI-DLC workflow context because this is template readiness and artifact discipline repair.

---

## Session Start Findings

- Read `PROJECT_STATUS.md`; the template remains clone-clean at `SETUP / NOT STARTED`.
- Reviewed active `session-logs/README.md`; active project session logs remain clean.
- Reviewed `ai-dlc-setup` as the local template repair workflow.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.

---

## Approved Fix Scope

The following findings are approved for execution:

- Clarify `AGENTS.md` artifact discipline so documentation/lifecycle artifacts live under `docs/`, while implementation code and tests can live in approved source/test folders.
- Make operations plan templates approval-gated checkbox execution plans, or add separate execution-plan templates.
- Clarify the clone checklist so project identity placeholders are not replaced inside reusable `_TEMPLATE.md`, archive, or legacy prompt files.
- Expand `setup_validation_TEMPLATE.md` to validate required subfolders, not only top-level phase folders.
- Add an archive README that tells agents historical archive content must not drive active workflow decisions.
- Clarify `setup_validation_TEMPLATE.md` placeholder wording so template placeholders are not treated as setup failures.
- Update `docs/02-construction/03-domain-design/README.md` so humans understand the folder stores per-Unit domain and logical design documents.

The following items remain excluded:

- Rename `User Stories`.
- Test tooling / pytest / unittest changes.

---

## Execution Plan

- [x] Update `AGENTS.md` artifact discipline to distinguish docs artifacts from implementation code/tests.
- [x] Update operations plan templates so deployment and observability plans include approval status and checkbox execution plans.
- [x] Update `TEMPLATE_CHECKLIST.md` placeholder guidance to avoid modifying reusable templates, archive files, and legacy prompt history.
- [x] Expand `docs/00-methodology/setup_validation_TEMPLATE.md` with all required AI-DLC subfolders and clearer placeholder wording.
- [x] Add `docs/00-methodology/archive/README.md` with active-workflow guardrails for historical content.
- [x] Update `docs/02-construction/03-domain-design/README.md` to clarify domain and logical design placement.
- [x] Run final checks for artifact-rule conflict, operations checkbox plans, setup validation coverage, archive guardrails, and excluded scope.
- [x] Archive this template-maintenance plan and write the final maintenance session log under `docs/00-methodology/archive/template-maintenance/`.

---

## Approval Status

Approved by human before execution.

---

## Final Check Results

- Active files no longer contain the old `docs/00-methodology/01-prompts/` workflow path.
- Active files no longer contain the old docs-only artifact discipline rule.
- Deployment and observability plan templates include approval status and checkbox execution plans.
- Setup validation template includes the required AI-DLC subfolders.
- Archive README exists and marks archive content as historical, not active guidance.
- `User Stories` naming remains unchanged.
- Test tooling changes remain excluded.
- `git status` and `git log --oneline -10` were attempted; both failed because this folder is not currently detected as a git repository.

---

## Expected Final State

- Agents can safely write code/tests to approved implementation folders without violating docs artifact discipline.
- Deployment and observability plan templates can serve as approval-gated execution plans.
- Clone checklist does not destroy reusable template placeholders.
- Setup validation checks all required subfolders.
- Archive history is clearly marked as historical, not active guidance.
- Domain-design folder naming is less confusing.
- User Stories naming remains unchanged.
- Test tooling remains unchanged.
