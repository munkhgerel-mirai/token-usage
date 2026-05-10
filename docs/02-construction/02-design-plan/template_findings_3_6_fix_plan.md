# Template Findings 3-6 Fix Plan

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Phase:** Construction / Template Maintenance  
**Scope:** Implement approved follow-up fixes for findings F-003, F-004, F-005, and F-006 from `template_audit_findings.md`.

## Inputs Reviewed During Session Start

- `ai-dlc-paper.md`
- `PROJECT_STATUS.md`
- Latest active session log: `session-logs/20260504_1458_codex_template-audit.md`
- `docs/02-construction/02-design-plan/template_audit_findings.md`
- `docs/00-methodology/01-skills/ai-dlc-setup/SKILL.md`
- Git readiness: unavailable; `git status` and `git log --oneline -10` failed because this folder is not detected as a git repository.

## Skills Used For Planning

- `ai-dlc-setup` - Used because the requested work repairs template readiness, setup validation, and approval-gated lifecycle guidance.

## Approval Status

Approved by human on 2026-05-04.

## Plan

- [x] Fix F-003 by expanding NFR coverage in `docs/01-inception/03-nfrs/nfrs_TEMPLATE.md`, `docs/00-methodology/01-skills/ai-dlc-inception/SKILL.md`, and `docs/00-methodology/quality_gate_checklist.md` so the workflow covers the full `nfr_catalog.md` categories or explicitly treats the original six as only the minimum set.
- [x] Fix F-004 by tightening Code Generation technology approval guidance in `docs/00-methodology/01-skills/ai-dlc-code-generation/SKILL.md` and `docs/00-methodology/quality_gate_checklist.md`, requiring approved ADRs in `technology_decisions.md` for binding technology choices unless explicitly approved in the code-generation plan.
- [x] Fix F-005 by adding no-session-log fallback guidance to `AGENTS.md` and `session-logs/README.md`, including that archived logs are recent context only unless explicitly requested.
- [x] Fix F-006 by adding expected active `_TEMPLATE.md` file validation to `docs/00-methodology/setup_validation_TEMPLATE.md` and aligning `docs/00-methodology/01-skills/ai-dlc-setup/SKILL.md` / `docs/00-methodology/quality_gate_checklist.md` so setup audit checks template files as well as folders and skills.
- [x] Run focused text checks for F-003 through F-006 to confirm the changed guidance is present and no old conflicting guidance remains in active files.
- [x] Update `PROJECT_STATUS.md` with the completed fix scope and remaining audit findings.
- [x] Write a session log under `session-logs/` with `Skills Used`, work completed, decisions, verification, and next steps.

## Out Of Scope

- F-001 stale Appendix A prompt paths.
- F-002 README artifact wording.
- F-007 standard approval-record format.
- Moving, renaming, or archiving existing files.
- Code or test implementation changes.

## Clarifications Needed

| ID | Question | Owner | Status |
|----|----------|-------|--------|
| Q-001 | None. The requested findings are specific and can be implemented conservatively. | Human | Not applicable |

## Execution Notes

- Do not execute beyond this plan until the human approves.
- Execute one checkbox at a time.
- Mark each checkbox complete after finishing it.
- Do not repair out-of-scope findings without a separate approved plan.
