# Newly Adopting Command Guide Plan

**Approval Status:** Approved by user request on 2026-05-20  
**Plan Type:** Construction / documentation clarity follow-up  

## Context

The user asked to explain the exact commands for `Newly Adopting Project Brownfield Adoption Flow`, including `git checkout -b adopt/ai-dlc-template-v0.2.0` and `copier copy --vcs-ref ...`.

Unrelated working-tree changes detected and intentionally excluded from this plan:

- `docs/00-methodology/gitignore_recommendations.md`
- `docs/00-methodology/releases/v0.1.0.md`

## Approved Checklist

- [x] Record the approved guide update plan in the AI-DLC construction plan folder.
- [x] Add explicit branch, Copier copy, report, policy check, setup audit, and brownfield discovery commands.
- [x] Explain when each command is run and what it should protect.
- [x] Verify the guide still preserves root `README.md` and `.gitignore`.
- [x] Preserve unrelated dirty edits.
- [x] Write a session log.

## Verification Results

- Confirmed the guide includes `git checkout -b adopt/ai-dlc-template-v0.2.0`.
- Confirmed the guide includes `copier copy --vcs-ref v0.2.0 https://github.com/miraitechnologies/ai_dlc_template.git .`.
- Confirmed the guide includes `python tools/ai_dlc_template_sync.py gitignore-report`.
- Confirmed the guide includes `python tools/ai_dlc_template_sync.py check-policy --base-ref main`.
- Confirmed the guide preserves root `README.md`, root `.gitignore`, `PROJECT_STATUS.md`, `src/**`, and `tests/**`.
