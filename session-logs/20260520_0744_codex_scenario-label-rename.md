# Session Log: Scenario Label Rename

## Duration

Single Codex working session on 2026-05-20.

## Skills Used

- 2026-05-20 - `ai-dlc-setup` - documentation governance cleanup.

## Summary Of Work Completed

- Replaced unclear `project-1` / `project-2` scenario labels in active methodology docs.
- Standardized on `Template-Adopted Project` and `Newly Adopting Project`.
- Left the prior historical governance plan unchanged.

## Decisions Made

- `Template-Adopted Project` means an existing repository already using the AI-DLC template.
- `Newly Adopting Project` means an existing repository adopting AI-DLC governance for the first time.
- Existing dirty edits in `docs/00-methodology/releases/v0.1.0.md` and the non-label hunk in `docs/00-methodology/gitignore_recommendations.md` were preserved.

## Verification

- Old-label search in `docs/00-methodology` returned no matches.
- Repo docs old-label search returned matches only in the prior historical `template_governance_plan.md`.
- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.

## Next Steps

- Commit and push the scoped label rename.

