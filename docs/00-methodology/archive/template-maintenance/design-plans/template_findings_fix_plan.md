# Template Findings Fix Plan

**Date:** 2026-05-03  
**Agent:** codex  
**Scope:** Apply the approved template review findings while excluding User Stories renaming and test tooling changes.

---

## Skills Used For Planning

- `skill-creator` - Used because this work updates skill-aligned templates and may update active skill guidance.
- `ai-dlc-setup` - Used as the local AI-DLC workflow context because this is template readiness and artifact discipline repair.

---

## Session Start Findings

- Read `PROJECT_STATUS.md`; the template is clone-clean and starts at `SETUP / NOT STARTED`.
- Reviewed active `session-logs/README.md`; no project-specific latest session log exists yet.
- Confirmed active `docs/02-construction/02-design-plan/` contains only reusable plan documentation and templates before this plan was created.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.

---

## Approved Fix Scope

The following findings are approved for execution:

- Fix Markdown table cells that contain unescaped `|` options.
- Add missing templates for outputs required by active skills.
- Split Logical Design content out of `domain_design_TEMPLATE.md`.
- Align clone checklist setup flow with `ai-dlc-setup`.
- Align `session-logs/README.md` with `AGENTS.md` by adding `Skills Used`.
- Make architecture artifact creation explicit in the lifecycle.
- Remove the redundant `## Results` section from `code_generation_report_TEMPLATE.md`.

The following items are excluded:

- Rename `User Stories` to `Requirements` or `Functional Requirements`.
- Test tooling / pytest / unittest changes.

---

## Execution Plan

- [x] Fix Markdown table option placeholders by replacing table-breaking `|` choices with slash or comma wording.
- [x] Remove Logical Design and technology mapping sections from `docs/02-construction/03-domain-design/domain_design_TEMPLATE.md`.
- [x] Add a separate `docs/02-construction/03-domain-design/logical_design_TEMPLATE.md` aligned with `ai-dlc-logical-design`.
- [x] Add missing output templates for code-generation, deployment, and observability skill outputs.
- [x] Update active skill guidance where needed so outputs map to the new templates and architecture artifact creation is explicit.
- [x] Update README/checklist/session-log docs to align setup flow and `Skills Used` session log requirements.
- [x] Remove redundant `## Results` from `docs/02-construction/04-code-generation/code_generation_report_TEMPLATE.md`.
- [x] Run final checks for table-breaking placeholders, missing output templates, stale domain/logical mixing, and excluded rename/test-tooling scope.
- [x] Archive this template-maintenance plan and write the final maintenance session log under `docs/00-methodology/archive/template-maintenance/`.

---

## Approval Status

Pending human approval before execution.

---

## Expected Final State

- Markdown tables render correctly.
- Domain Design remains technology-agnostic.
- Logical Design has its own template.
- Every active skill output has an obvious template or documented structure.
- Setup checklist and session log docs match active governance.
- Architecture work is no longer orphaned.
- User Stories naming remains unchanged.
- Test tooling remains unchanged.

---

## Final Check Results

- No active table-breaking `<A|B|C>` placeholders remain outside archive and legacy prompt history.
- `domain_design_TEMPLATE.md` no longer contains `Logical Design` or `Non-Binding Technology Mapping`.
- `logical_design_TEMPLATE.md` contains the logical-design technology mapping section.
- Missing output templates were added for setup validation, code-generation test results, deployment guide, rollback plan, logging guide, metrics guide, alerting guide, and runbooks.
- `User Stories` naming remains active and unchanged.
- No test tooling changes were made.
- `git status` and `git log --oneline -10` still fail because this folder is not currently detected as a git repository.
