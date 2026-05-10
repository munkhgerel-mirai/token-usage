# Template Re-Audit Fix Plan

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Phase:** Construction / Template Maintenance  
**Scope:** Implement approved fixes for re-audit findings RF-001 through RF-005.

## Inputs Reviewed During Session Start

- `ai-dlc-paper.md`
- `PROJECT_STATUS.md`
- Latest active session log: `session-logs/20260504_2012_codex_template-reaudit.md`
- Active setup skill: `docs/00-methodology/01-skills/ai-dlc-setup/SKILL.md`
- Re-audit findings: `docs/02-construction/02-design-plan/template_reaudit_findings.md`
- Git readiness: unavailable; `git status` failed because this folder is not detected as a git repository.

## Skills Used For Planning

- `ai-dlc-setup` - Used because this is a template maintenance repair that updates readiness, approval, and lifecycle guidance.

## Approval Status

Approved by human on 2026-05-04.

## Plan

- [x] Fix RF-001 and RF-002 in `README.md` by making clone-readiness the first post-clone workflow and clarifying that lifecycle documentation belongs under `docs/`, while implementation code and tests belong in approved runtime/test folders.
- [x] Fix RF-003 in `ai-dlc-paper.md` by neutralizing or relocating stale Appendix A prompt guidance so mandatory session-start reading cannot direct agents to legacy folders.
- [x] Fix RF-004 by adding or standardizing approval evidence guidance across lifecycle output templates and related skills, without changing the plan-first approval gate.
- [x] Fix RF-005 by clarifying in `docs/00-methodology/01-skills/README.md` that explicit skill names are the active folder names and `skill_to_artifact_map.md` governs actual workflow selection.
- [x] Run targeted validation searches for stale legacy paths, README artifact wording conflicts, approval evidence fields, and skill-order guidance.
- [x] Update `docs/02-construction/02-design-plan/template_reaudit_findings.md` with implemented status notes for RF-001 through RF-005.
- [x] Update `PROJECT_STATUS.md` with the fix result and remaining risks, if any.
- [x] Write a session log under `session-logs/` with `Skills Used`, changed paths, validation notes, and next steps.

## Outputs

- Updated `README.md`
- Updated `ai-dlc-paper.md`
- Updated lifecycle output templates and related skill guidance as needed
- Updated `docs/00-methodology/01-skills/README.md`
- Updated `docs/02-construction/02-design-plan/template_reaudit_findings.md`
- Updated `PROJECT_STATUS.md`
- Session log under `session-logs/`

## Execution Notes

- Do not execute beyond this plan until the human approves.
- Execute one checkbox at a time.
- Mark each checkbox complete after finishing it.
- Keep changes scoped to RF-001 through RF-005.
