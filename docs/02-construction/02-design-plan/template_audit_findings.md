# Template Audit Findings

**Project:** AI-DLC Template  
**Date:** 2026-05-04  
**Agent:** codex  
**Scope:** Active template files only. Archived template-maintenance files were used only as recent context.

## Summary

The active template is broadly coherent: required lifecycle folders exist, the skill pack is present, plan-first execution is consistently emphasized, and code/test placement is mostly separated from documentation artifact placement.

The main risks are not structural absence; they are ambiguity risks where agents may follow stale guidance, under-capture NFRs, or treat non-binding technology notes as implementation approval.

## Findings

### F-001 - Active canonical paper includes stale legacy prompt paths

- **Severity:** High
- **Evidence:** `ai-dlc-paper.md` lines 195-231 include Appendix A prompts that direct agents to `aidlc-docs/`, `aidlc-docs/plans`, `aidlc-docs/story-artifacts`, `aidlcdocs/design-artifacts`, and `/design`.
- **Risk:** `AGENTS.md` requires every session to read `ai-dlc-paper.md`. Because the paper is named as canonical methodology context, an agent may follow Appendix A and create artifacts outside the active `docs/` structure, bypassing the current phase folders and plan locations.
- **Recommended fix:** Add an explicit note before Appendix A that the appendix is historical/reference-only for this template and that `AGENTS.md`, active skills, and `docs/` folder rules supersede the old prompt paths. Alternatively move Appendix A into archive and keep only the methodology definition in the active paper.

### F-002 - README overstates docs-only artifact placement

- **Severity:** Medium
- **Evidence:** `README.md` line 57 says all artifacts must live in `docs/`; `AGENTS.md` lines 23-26 correctly distinguish documentation/lifecycle artifacts under `docs/` from implementation code/tests in `src/` and `tests/`.
- **Risk:** A user or agent reading the README first may place code generation outputs, tests, or runtime artifacts under `docs/`, contradicting the agent guide and code-generation skill.
- **Recommended fix:** Change the README wording to match `AGENTS.md`: lifecycle/documentation artifacts live under `docs/`; implementation code and tests live in approved runtime/test folders.

### F-003 - NFR workflow omits categories present in the catalog

- **Severity:** Medium
- **Evidence:** `ai-dlc-inception/SKILL.md` line 25 and `nfrs_TEMPLATE.md` lines 9-14 cover performance, reliability, usability, security, scalability, and compliance. `nfr_catalog.md` also includes operability, maintainability, privacy, and cost.
- **Risk:** Inception may miss operational readiness, maintenance, privacy, and cost requirements until late Construction or Operations. This can cause downstream design rework or untracked risks.
- **Recommended fix:** Expand `nfrs_TEMPLATE.md`, the Inception skill, and the NFR quality gate to include the full catalog, or explicitly label the six current categories as minimum required categories and require the catalog to be reviewed for applicability.

### F-004 - Binding technology approval boundary is ambiguous

- **Severity:** Medium
- **Evidence:** `logical_design_TEMPLATE.md` lines 32-36 defines non-binding technology mapping. `technology-decision/SKILL.md` lines 26-31 requires recommendations to remain proposed until approval and records binding decisions in `technology_decisions.md`. `code-generation/SKILL.md` lines 18 and 40 say technology can be used if approved in the logical design.
- **Risk:** An agent may interpret an approved Logical Design document as approval to install or use a database/framework/cloud SDK even when the technology mapping was explicitly non-binding and no ADR approval exists.
- **Recommended fix:** Update code-generation guidance to require an approved `technology_decisions.md` ADR for databases, frameworks, cloud SDKs, dependencies, infrastructure tools, and runtime platforms, unless the human explicitly approves the choice in the code-generation plan.

### F-005 - Session-start guidance has no fallback when no active session logs exist

- **Severity:** Low
- **Evidence:** `AGENTS.md` lines 43-46 requires reading the latest session log in `session-logs/`. The active `session-logs/` folder currently only has `README.md`; recent template-maintenance logs are archived outside the active session log folder.
- **Risk:** Fresh clones or template-maintenance sessions may either treat absence of a session log as a blocker or silently consult archived logs as active guidance.
- **Recommended fix:** Add a fallback rule: if no session log exists in `session-logs/`, document that in the plan/session log and continue; archived logs are recent context only unless the user explicitly asks to audit archive history.

### F-006 - Setup validation does not verify expected template files

- **Severity:** Low
- **Evidence:** `setup_validation_TEMPLATE.md` lines 14-61 checks root artifacts, required folders, and skill files, but does not check phase templates such as `intent_clarification_TEMPLATE.md`, `nfrs_TEMPLATE.md`, `domain_design_TEMPLATE.md`, deployment templates, or observability templates.
- **Risk:** A clone could pass setup validation while missing a lifecycle template needed by the skills. Agents would discover the gap later during execution.
- **Recommended fix:** Add a "Template File Validation" section listing expected active `_TEMPLATE.md` files by phase.

### F-007 - Approved input checks lack a standard approval-record format

- **Severity:** Low
- **Evidence:** Several skills begin by requiring approved inputs, for example `domain-design/SKILL.md` line 12, `logical-design/SKILL.md` line 12, `deployment/SKILL.md` line 12, and `operations-observability/SKILL.md` line 12. The template does not define a standard field or status value that proves an upstream artifact is approved.
- **Risk:** Agents may treat existence of an artifact as approval, while humans may expect a separate approval record.
- **Recommended fix:** Add a standard `Approval Status` field to lifecycle output templates or define that approval is recorded in the governing plan under `Approval Status`.

## Positive Checks

- Required root artifacts and phase folders are present.
- Active skill files `00` through `09` exist.
- Plan-first and approval-gated execution appears consistently in active skills.
- Deployment and observability plan templates include checkbox execution plans and explicit approval status.
- Placeholder preservation guidance correctly excludes reusable `_TEMPLATE.md`, archive files, and legacy prompts.
- Placeholder code and tests are clearly marked as non-production.

## Recommended Follow-Up Order

1. Fix stale Appendix A guidance in `ai-dlc-paper.md`.
2. Align README artifact wording with `AGENTS.md`.
3. Expand or clarify NFR coverage.
4. Tighten code-generation technology approval language.
5. Add session-log fallback and template-file validation.
6. Standardize approval status fields across lifecycle artifacts.
