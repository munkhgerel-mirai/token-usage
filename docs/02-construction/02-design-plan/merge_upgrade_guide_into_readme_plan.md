# Merge Upgrade Guide Into README Plan

**Approval Status:** Approved by user request on 2026-05-20  
**Plan Type:** Construction / documentation consolidation follow-up  

## Context

The user approved consolidating the standalone template upgrade/adoption guide into the root `README.md`. The root README should keep its existing introduction and quick-start content, then include the full Template Upgrade And Adoption guidance.

Unrelated working-tree changes detected and intentionally excluded from this plan:

- `docs/00-methodology/gitignore_recommendations.md`
- `docs/00-methodology/releases/v0.1.0.md`

## Approved Checklist

- [x] Record the approved merge plan in the AI-DLC construction plan folder.
- [x] Add Template Upgrade And Adoption guidance to root `README.md`.
- [x] Remove the standalone methodology upgrade guide after merging its content.
- [x] Update active methodology, setup validation, release, and test references.
- [x] Verify active references no longer point to the removed guide.
- [x] Run the template sync policy tests.
- [ ] Write a session log.

## Verification Results

- Removed-guide reference search - no matches.
- `README.md` contains `Template Upgrade And Adoption`, `Template-Adopted Project Upgrade Flow`, and `Newly Adopting Project Brownfield Adoption Flow`.
- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.

