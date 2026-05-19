# Scenario Label Rename Plan

**Approval Status:** Approved by user request on 2026-05-20  
**Plan Type:** Construction / documentation clarity follow-up  

## Context

The template governance docs used numbered shorthand scenario names. The user selected clearer labels:

- Existing template-consuming repositories -> `Template-Adopted Project`
- Repositories adopting AI-DLC for the first time -> `Newly Adopting Project`

Historical approved plan records must not be rewritten.

## Approved Checklist

- [x] Record the approved rename plan in the AI-DLC construction plan folder.
- [x] Update active methodology and release docs with selected scenario labels.
- [x] Leave historical approved plan records unchanged.
- [x] Preserve unrelated dirty edits in `docs/00-methodology/gitignore_recommendations.md` and `docs/00-methodology/releases/v0.1.0.md`.
- [x] Verify old labels no longer appear in active methodology docs.
- [x] Write a session log.

## Verification Results

- Old-label search in `docs/00-methodology` - no matches.
- Repo docs old-label search - remaining matches are only in the prior historical `template_governance_plan.md`.
- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.
