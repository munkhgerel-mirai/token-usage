# Template Audit Plan

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Phase:** Construction / Template Maintenance  
**Scope:** Full read-through audit of the AI-DLC template for missing, inconsistent, risky, error-prone, or likely-to-fail guidance and artifacts.

## Inputs Reviewed During Session Start

- `ai-dlc-paper.md`
- `PROJECT_STATUS.md`
- `session-logs/README.md`
- Latest archived template-maintenance session log: `docs/00-methodology/archive/template-maintenance/session-logs/20260504_1449_codex_technology-decision-skill.md`
- Active construction plan folder: `docs/02-construction/02-design-plan/`
- Selected skill: `ai-dlc-setup`
- Git readiness: unavailable; `git status` and `git log --oneline -10` failed because this folder is not detected as a git repository.

## Approval Status

Approved by human on 2026-05-04.

## Plan

- [x] Inventory all active template files and classify them by lifecycle area: root, methodology, Inception, Construction, Operations, source, tests, and session logs.
- [x] Read all active template documentation and lifecycle artifacts, excluding archived historical content except where needed for recent context.
- [x] Audit AI-DLC workflow compliance: plan-first rule, approval gates, step-by-step checkbox execution, artifact locations, session start/end requirements, skill usage, and git guidance.
- [x] Audit template usability risks: unresolved placeholders, naming inconsistencies, missing README guidance, confusing folder boundaries, missing templates, stale references, and clone-readiness hazards.
- [x] Audit execution risks: commands or guidance that may mutate state unexpectedly, rely on unavailable dependencies, contradict sandbox/source-test placement rules, or cause agents to skip required approval.
- [x] Audit methodology consistency across skills, artifact map, quality gates, templates, and `PROJECT_STATUS.md`.
- [x] Produce a findings report with severity, evidence file paths, risk explanation, and recommended fixes.
- [x] Update the plan checkboxes one step at a time as each audit step completes.
- [x] At session end, update required status/session artifacts with `Skills Used` and final outcomes.

## Outputs

- Findings report under `docs/02-construction/02-design-plan/`
- Updated `docs/02-construction/02-design-plan/setup_plan.md`
- Session log under `session-logs/`
- `PROJECT_STATUS.md` update if the audit changes known status, risks, or next steps

## Clarifications Needed

| ID | Question | Owner | Status |
|----|----------|-------|--------|
| Q-001 | Should archived historical files be included in the full audit, or only consulted for recent context while active template files receive the detailed review? | Human | Answered: use archive only for recent context; fully audit active template files. |

## Execution Notes

- No audit execution begins until explicit human approval is recorded.
- Execute one checkbox at a time.
- Mark each checkbox complete after finishing it.
- Do not move, rename, or repair template files unless a follow-up fix plan is approved.
