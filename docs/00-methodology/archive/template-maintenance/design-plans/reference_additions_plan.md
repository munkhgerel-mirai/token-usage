# AI-DLC Reference Additions Plan

**Date:** 2026-05-04  
**Agent:** codex  
**Scope:** Add the approved methodology references: skill-to-artifact map, quality gate checklist, NFR catalog, and DDD reference.

---

## Goal

Improve the template's reusable methodology guidance so agents and software engineers can understand what each skill produces, how artifacts are quality-gated, how to write measurable NFRs, and how to apply DDD concepts consistently.

---

## Proposed Files

- `docs/00-methodology/skill_to_artifact_map.md`
- `docs/00-methodology/quality_gate_checklist.md`
- `docs/00-methodology/nfr_catalog.md`
- `docs/00-methodology/ddd_reference.md`
- Update `docs/00-methodology/README.md`

---

## Execution Plan

- [x] Add `skill_to_artifact_map.md` mapping each AI-DLC skill to inputs, plans, outputs, templates, approval gates, and next steps.
- [x] Add `quality_gate_checklist.md` with done criteria for setup, inception, units, brownfield discovery, domain design, logical design, code generation, deployment, and observability artifacts.
- [x] Add `nfr_catalog.md` with examples for performance, reliability, usability, security, scalability, compliance, operability, maintainability, privacy, and cost.
- [x] Add `ddd_reference.md` explaining aggregates, entities, value objects, domain events, repository interfaces, factories, domain services, invariants, and bounded contexts.
- [x] Update `docs/00-methodology/README.md` to link the new references.
- [x] Run consistency checks for paths, old prompt references, and table formatting.
- [x] Archive this template-maintenance plan and write a session log under `docs/00-methodology/archive/template-maintenance/`.

---

## Approval Status

Approved by the human before adding the reference files.

---

## Excluded Scope

- Do not rename `User Stories`.
- Do not change test tooling.
- Do not edit implementation code.

---

## Consistency Check Results

- Confirmed all four reference files exist under `docs/00-methodology/`.
- Confirmed `docs/00-methodology/README.md` links all four references.
- Checked active methodology/construction/root files for old `01-prompts`, `prompts.md`, `session_log.md`, and `01-skills/skills.md` references; no matches found outside excluded archive/legacy paths.
- Checked the new references for table-breaking pipe placeholders; no matches found.
- A broad active-scope `rg` check timed out on several README files, so checks were rerun in smaller scoped commands.
- Attempted `git status` and `git log --oneline -10`; both failed because this folder is not currently detected as a git repository.
