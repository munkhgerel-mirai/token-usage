# Session Log: Merge Upgrade Guide Into README

## Duration

Single Codex working session on 2026-05-20.

## Skills Used

- 2026-05-20 - `ai-dlc-setup` - documentation consolidation follow-up.

## Summary Of Work Completed

- Merged the template upgrade and adoption guide into the root `README.md`.
- Removed the standalone methodology upgrade guide.
- Updated active references in methodology README, setup validation template, v0.2.0 release notes, and sync policy tests.

## Decisions Made

- Root `README.md` now carries the canonical Template Upgrade And Adoption instructions.
- Historical plan/session records were not rewritten.
- Existing unrelated dirty edits in `gitignore_recommendations.md` and `v0.1.0.md` were left untouched.

## Verification

- Removed-guide reference search returned no matches.
- Root `README.md` contains both Template-Adopted and Newly Adopting flow headings.
- `python -m pytest tests/test_template_sync_policy.py` - passed, 7 tests.

## Next Steps

- Commit and push the scoped README consolidation.

