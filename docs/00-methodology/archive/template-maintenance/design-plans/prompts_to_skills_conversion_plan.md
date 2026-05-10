# Prompts to Skills Conversion Plan

**Date:** 2026-05-01  
**Agent:** codex  
**Scope:** Rename `docs/00-methodology/01-prompts/` to `docs/00-methodology/01-skills/` and convert every prompt artifact into a skill artifact with human approval at each step.

---

## Session Start Findings

- Read `ai-dlc-paper.md`.
- Read `PROJECT_STATUS.md`; it still contains placeholders and does not identify an active phase.
- Read latest session log; only `session-logs/README.md` exists.
- Reviewed methodology artifacts in `docs/00-methodology/01-prompts/`.
- Selected `00_setup_prompt.md` as the closest existing prompt because this is a methodology/setup structure change.
- Applied `skill-creator` guidance for skill structure: each skill should have a concise `SKILL.md` with `name` and `description` frontmatter, plus optional resources only when needed.
- Attempted `git status` and `git log --oneline -10`; both failed because this directory is not currently detected as a git repository.

---

## Proposed Target Structure

Pending approval, use this structure:

```text
docs/00-methodology/01-skills/
├── README.md
├── skills.md
├── 00-setup/
│   └── SKILL.md
├── 01-inception/
│   └── SKILL.md
├── 02-units/
│   └── SKILL.md
├── 03-domain-design/
│   └── SKILL.md
├── 04-logical-design/
│   └── SKILL.md
├── 05-code-generation/
│   └── SKILL.md
├── 06-deployment/
│   └── SKILL.md
└── 07-operations-observability/
    └── SKILL.md
```

`skills.md` would replace `prompts.md` as the lifecycle log after approval.

---

## Approval Checkpoints

- Before converting each prompt, present the proposed skill name, description, trigger conditions, workflow steps, outputs, and approval gates to the human.
- Convert only the currently approved prompt/skill.
- After converting each skill, mark its checkbox complete in this plan.
- Do not move, rename, or delete existing prompt artifacts until the human approves the specific conversion and folder rename step.

---

## Execution Plan

- [x] Confirm the target skill format and naming convention with the human.
- [x] Inventory existing prompt artifacts and map each prompt to one skill.
- [x] Update the prompt usage log requirement into a skill usage log requirement, with human approval.
- [x] Convert `00_setup_prompt.md` into `00-setup/SKILL.md` after human approval of the proposed content.
- [x] Convert `01_inception_prompt.md` into `01-inception/SKILL.md` after human approval of the proposed content.
- [x] Convert `02_units_prompt.md` into `02-units/SKILL.md` after human approval of the proposed content.
- [x] Convert `03_domain_design_prompt.md` into `03-domain-design/SKILL.md` after human approval of the proposed content.
- [x] Convert `04_logical_design_prompt.md` into `04-logical-design/SKILL.md` after human approval of the proposed content.
- [x] Convert `05_code_generation_prompt.md` into `05-code-generation/SKILL.md` after human approval of the proposed content.
- [x] Convert `06_deployment_prompt.md` into `06-deployment/SKILL.md` after human approval of the proposed content.
- [x] Convert `07_operations_observability_prompt.md` into `07-operations-observability/SKILL.md` after human approval of the proposed content.
- [x] Rename `docs/00-methodology/01-prompts/` to `docs/00-methodology/01-skills/` after all individual conversions are approved.
- [x] Update references from `01-prompts` / prompts / `prompts.md` to `01-skills` / skills / `skills.md` in methodology docs after human approval.
- [x] Update `PROJECT_STATUS.md` with the completed methodology conversion status.
- [x] Write a session log in `session-logs/` with duration, completed work, decisions, and next steps.
- [x] Run final checks for broken `01-prompts` references and unresolved placeholders introduced by this work.

---

## Open Questions for Approval

1. Should each prompt become a separate folder with `SKILL.md` exactly as proposed above?
2. Should `prompts.md` be renamed to `skills.md`, or should a new `skills.md` be created while preserving the old prompt log?
3. Should the old prompt files be removed after conversion, or preserved in a legacy/archive location under `docs/`?

---

## Approval Request

Please review and approve this plan before execution. I will not perform the folder rename or prompt-to-skill conversion until approval is explicit.
