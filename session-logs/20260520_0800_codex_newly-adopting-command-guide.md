# Session Log: Newly Adopting Command Guide

## Duration

Single Codex working session on 2026-05-20.

## Skills Used

- 2026-05-20 - `ai-dlc-setup` - documentation governance clarification.

## Summary Of Work Completed

- Expanded `Newly Adopting Project Brownfield Adoption Flow` with concrete commands.
- Added preflight checks, adoption branch creation, `copier copy`, `.gitignore` report, policy check, setup audit, brownfield discovery, and scoped commit commands.
- Clarified that commands run from the Newly Adopting Project root, not the template repository.

## Decisions Made

- Newly adopting brownfield projects use `copier copy --vcs-ref v0.2.0 ... .` because no dedicated `adopt` wrapper command exists yet.
- Project-owned root `README.md`, root `.gitignore`, `PROJECT_STATUS.md`, `src/**`, and `tests/**` must be preserved unless explicitly approved.
- Existing unrelated dirty edits in `gitignore_recommendations.md` and `v0.1.0.md` were left untouched.

## Verification

- Confirmed the guide includes branch creation, Copier copy, `.gitignore` report, policy check, setup audit, brownfield discovery, and scoped commit commands.
- Confirmed the guide still states project-owned files must be preserved.

## Next Steps

- Consider adding a dedicated `python tools/ai_dlc_template_sync.py adopt` command in a future governance release.

