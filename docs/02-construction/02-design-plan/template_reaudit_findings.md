# Template Re-Audit Findings

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Scope:** Active template files after clone-readiness skill addition and skill-pack alignment. Archive and legacy prompt files were used only as context unless active files pointed to them.

## Summary

The template is broadly consistent after the clone-readiness addition. The skill-pack naming is clean in active references, clone-readiness is represented in the checklist, setup validation, quality gates, and skill map, and the code-generation technology approval boundary is now materially safer than before.

Remaining risks are concentrated in active first-read guidance and approval evidence:

- `README.md` still describes the old startup order and artifact rule.
- `ai-dlc-paper.md` Appendix A still contains legacy folder instructions, while `AGENTS.md` requires agents to read this file at session start.
- Many lifecycle output templates still lack a standard approval status field.
- Skill ordering is technically valid, but catalog presentation and lifecycle map order can still confuse when brownfield discovery or technology decision should be selected.

## Findings

### RF-001 - README quick start bypasses clone-readiness

- **Severity:** Medium
- **Evidence:** `README.md` lines 17-23 instruct users to clone, manually replace placeholders, read root files, start the agent, and begin the workflow. It does not mention `ai-dlc-clone-readiness`. `PROJECT_STATUS.md` and `TEMPLATE_CHECKLIST.md` now say clone-readiness should run immediately after cloning.
- **Risk:** A fresh project may skip the new cleanup skill, leaving template-maintenance plans, session logs, and project-status history in the new project. Manual placeholder replacement can also modify reusable `_TEMPLATE.md` files or historical records that clone-readiness explicitly protects.
- **Recommended fix:** Update `README.md` Quick Start so the first post-clone workflow is: read `AGENTS.md`, run `ai-dlc-clone-readiness`, approve `clone_readiness_plan.md`, then run `ai-dlc-setup`.
- **Implementation status:** Fixed on 2026-05-04 in `README.md`.

### RF-002 - README artifact placement rule conflicts with code/test placement

- **Severity:** Medium
- **Evidence:** `README.md` line 57 says all artifacts must live under `docs/`. `AGENTS.md` lines 24-25 and `skill_to_artifact_map.md` lines 10-11 distinguish lifecycle documentation under `docs/` from implementation code and tests in approved runtime folders such as `src/` and `tests/`.
- **Risk:** Agents may write source code, tests, generated runtime files, or deployment code into documentation folders, especially when following the README as the visible public entry point.
- **Recommended fix:** Replace the README wording with: lifecycle/documentation artifacts live under `docs/`; implementation code and tests live under approved runtime/test folders such as `src/` and `tests/`.
- **Implementation status:** Fixed on 2026-05-04 in `README.md`.

### RF-003 - `ai-dlc-paper.md` Appendix A contains active stale workflow prompts

- **Severity:** High
- **Evidence:** `AGENTS.md` requires reading `ai-dlc-paper.md` at session start. `ai-dlc-paper.md` lines 195-231 include Appendix A prompts that direct agents to `aidlc-docs/`, `aidlc-docs/plans`, `aidlc-docs/story-artifacts`, `aidlcdocs/design-artifacts`, and `/design`.
- **Risk:** Because this file is mandatory session-start context, an agent can ingest contradictory folder rules before choosing a skill. This can lead to plans or artifacts being written outside the approved `docs/01-inception`, `docs/02-construction`, and `docs/03-operations` structure.
- **Recommended fix:** Either update Appendix A prompts to current template paths and skill names, or move the legacy Appendix A prompt examples into `docs/00-methodology/01-skills/legacy-prompts/` and add a short note in `ai-dlc-paper.md` pointing to current methodology files.
- **Implementation status:** Fixed on 2026-05-04 in `ai-dlc-paper.md` by replacing stale Appendix A prompt instructions with current template workflow guidance.

### RF-004 - Approved-input checks still lack one standard artifact approval field

- **Severity:** Medium
- **Evidence:** Skills such as domain design, logical design, code generation, deployment, and observability require approved inputs. Only plan templates and `technology_decisions_TEMPLATE.md` consistently expose approval status or approval records. A scan of active `_TEMPLATE.md` files found many lifecycle output templates without `Approval Status`, including Inception outputs, `domain_design_TEMPLATE.md`, `logical_design_TEMPLATE.md`, `system_architecture_TEMPLATE.md`, `deployment_guide_TEMPLATE.md`, and observability guide templates.
- **Risk:** A downstream skill may treat an artifact as approved because its governing plan was approved, while the generated output itself has not been reviewed. Another agent may make the opposite assumption and block unnecessarily.
- **Recommended fix:** Define one canonical approval rule. Preferred: add a compact `Approval Status` field to lifecycle output templates, or explicitly state in every skill that artifact approval is recorded in the governing plan and must name the approved output paths.
- **Implementation status:** Fixed on 2026-05-04 by adding approval evidence to active `_TEMPLATE.md` files and updating `skill_to_artifact_map.md` plus `quality_gate_checklist.md`.

### RF-005 - Numbered skill order and decision-flow order can still be misread

- **Severity:** Low
- **Evidence:** `docs/00-methodology/01-skills/README.md` lists skill folders in numeric order: clone-readiness, setup, inception, units, domain design, logical design, code generation, deployment, operations, brownfield discovery, technology decision. `skill_to_artifact_map.md` places brownfield discovery before domain design and technology decision before code generation in decision-flow context.
- **Risk:** The folder numbering is clean, but a user or agent may infer that brownfield discovery and technology decision are late lifecycle steps because their numbers are `09` and `10`. This is mostly an orientation risk because the skill map itself gives correct “use when” guidance.
- **Recommended fix:** Add one sentence to the skill README clarifying that numeric order is a stable catalog order, while `skill_to_artifact_map.md` governs actual workflow selection.
- **Implementation status:** Fixed on 2026-05-04 in `docs/00-methodology/01-skills/README.md`.

## Checks With No New Findings

- Active references to obsolete skill paths were not found outside historical context.
- Clone-readiness now appears in `TEMPLATE_CHECKLIST.md`, `setup_validation_TEMPLATE.md`, `quality_gate_checklist.md`, `skill_to_artifact_map.md`, and `PROJECT_STATUS.md`.
- Session-log fallback behavior is present in `AGENTS.md` and `session-logs/README.md`.
- Setup validation now checks expected active `_TEMPLATE.md` files.
- Code-generation guidance now requires approved ADRs or explicit plan approval for binding technology choices.

## Recommended Fix Order

1. Fix `README.md` startup order and artifact placement wording.
2. Fix or relocate stale Appendix A prompts in `ai-dlc-paper.md`.
3. Standardize approval evidence across lifecycle output templates and skills.
4. Add a short catalog-vs-workflow note to the skill README.
