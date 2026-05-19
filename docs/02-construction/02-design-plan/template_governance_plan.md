# AI-DLC Template Governance Implementation Plan

**Approval Status:** Approved by user request on 2026-05-20  
**Plan Type:** Construction / template governance  
**Skill Selected:** `ai-dlc-setup` for template readiness and governance hardening  

## Context

The current `ai_dlc_template` repository remains the canonical AI-DLC template. This plan implements versioned template governance so downstream projects can adopt or upgrade the template without overwriting project-owned files.

No prior active session log was present beyond `session-logs/README.md`.

## Approved Checklist

- [x] Record the approved implementation plan in the AI-DLC construction plan folder.
- [x] Document template-owned, project-owned, and manual-merge file policy.
- [x] Document `.gitignore` preservation and recommendation policy.
- [x] Add canonical release notes for `v0.1.0` from the `comment.md` draft.
- [x] Add `v0.2.0` release notes for managed-template governance.
- [x] Add a template upgrade guide covering project-1 upgrade and project-2 brownfield adoption.
- [x] Add Copier-first template metadata for managed project generation and update tracking.
- [x] Add a sync wrapper that enforces ownership policy and reports `.gitignore` recommendations.
- [x] Add tests for ownership classification and recommendation reporting.
- [x] Run verification and record the results.
- [x] Update session status artifacts and write a session log.

## User-Approved Constraints

- `README.md` is project-owned in downstream projects and must not be overwritten during upgrade or brownfield adoption.
- `.gitignore` is project-owned in downstream projects and must not be overwritten during upgrade or brownfield adoption.
- Template `.gitignore` changes are recommendations only after initial project creation.
- `AGENTS.md` is manual-merge because it contains reusable governance and project-specific operating rules.
- Project-owned changes require explicit human approval outside automatic template sync.

## Verification Plan

- Run unit tests for the template sync policy.
- Run Python compile checks for the sync wrapper.
- Confirm `v0.1.0` and `v0.2.0` release docs exist.
- Confirm the upgrade guide distinguishes project-1 upgrade from project-2 brownfield adoption.

## Verification Results

- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.
- `python -m pytest` - passed, 8 tests.
- `python -m compileall tools tests` - passed.
- `python tools\ai_dlc_template_sync.py classify README.md .gitignore AGENTS.md docs\00-methodology\template_ownership.md src\placeholder_app.py` - confirmed `README.md` and `.gitignore` are project-owned, `AGENTS.md` is manual-merge, methodology docs are template-owned, and `src/**` is project-owned.
