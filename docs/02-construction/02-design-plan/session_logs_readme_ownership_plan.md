# Session Logs README Ownership Plan

**Approval Status:** Approved by user request on 2026-05-20  
**Plan Type:** Construction / template governance follow-up  

## Context

The prior managed-template governance release classified all `session-logs/**` files as project-owned. The user approved a follow-up change to make only `session-logs/README.md` template-owned while preserving real session log entries as project-owned.

Unrelated working-tree change detected and intentionally excluded from this plan: `docs/00-methodology/releases/v0.1.0.md`.

## Approved Checklist

- [x] Record the approved follow-up plan in the AI-DLC construction plan folder.
- [x] Update ownership classifier so `session-logs/README.md` is template-owned.
- [x] Keep all generated session log entries under `session-logs/**` project-owned.
- [x] Update Copier config so generated session logs are excluded while `session-logs/README.md` remains updateable.
- [x] Update template ownership and upgrade metadata/docs.
- [x] Update tests for the exact README exception and real session log blocking.
- [x] Run verification and record results.

## Verification Results

- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.
- `python -m pytest` - passed, 8 tests.
- `python -m compileall tools tests` - passed.
- `python tools\ai_dlc_template_sync.py classify README.md session-logs\README.md session-logs\20260520_1200_codex.md` - confirmed root `README.md` and real session logs are project-owned while `session-logs/README.md` is template-owned.
