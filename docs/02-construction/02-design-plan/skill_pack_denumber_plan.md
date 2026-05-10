# Skill Pack Denumber Plan

**Date:** 2026-05-07  
**Agent:** codex  
**Selected Skill:** `ai-dlc-setup`  
**Approval Status:** User requested execution in this session.

## Context

The active AI-DLC skill pack used catalog-numbered folder prefixes. The requested target naming removes numeric prefixes and uses the explicit skill names, for example `ai-dlc-clone-readiness`.

## Plan

- [x] Read session-start context and inspect current skill pack layout.
- [x] Rename active skill folders from numeric catalog names to `ai-dlc-*` names.
- [x] Move `ddd_reference.md` and `nfr_catalog.md` into the matching skill `references/` folders.
- [x] Add `agents/openai.yaml` for each active skill.
- [x] Update active documentation and validation templates to reference the new skill folder names and moved references.
- [x] Verify there are no stale active references to the old numeric skill paths.
- [x] Update `PROJECT_STATUS.md` and write a session log.
