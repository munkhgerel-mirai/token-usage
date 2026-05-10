# AI-DLC Project Template

A simple starter repo for the **[AI-Driven Development Lifecycle (AI-DLC)](https://prod.d13rzhkk8cj2z0.amplifyapp.com)**.

---

## What This Template Provides

- A ready-made folder structure for all AI-DLC phases
- Skills that enforce plan-first and human approval gates
- `AGENTS.md` that ties the workflow together
- Example template documents for each phase
- Minimal placeholder code and tests you can replace

---

## Quick Start

1. **Clone and rename** this repository.
2. **Read** `AGENTS.md` and `PROJECT_STATUS.md` to understand how progress is tracked.
3. **Start the agent** and run `ai-dlc-clone-readiness` before normal setup.
4. **Approve** `docs/02-construction/02-design-plan/clone_readiness_plan.md`; let the agent replace project identity placeholders and clean clone-specific history only as approved.
5. **Run** `ai-dlc-setup` to validate structure, templates, placeholders, and git readiness.
6. **Begin the workflow:** agent proposes a checkbox plan -> human approves -> agent executes one checkbox at a time -> human validates outputs.

---

## Repository Structure (Template)

```
ai_dlc_template/
├── AGENTS.md
├── PROJECT_STATUS.md
├── TEMPLATE_CHECKLIST.md
├── ai-dlc-paper.md
├── docs/
│   ├── 00-methodology/
│   │   └── 01-skills/
│   ├── 01-inception/
│   ├── 02-construction/
│   └── 03-operations/
├── session-logs/
├── src/
│   └── placeholder_app.py
└── tests/
    └── test_placeholder.py
```

---

## How to Use AI-DLC Here

- **Phase 0 (Clone Readiness):** Use the clone-readiness skill immediately after cloning for a real project.
- **Phase 0 (Setup):** Use the setup skill to validate structure and tooling after clone-specific cleanup.
- **Phase 1 (Inception):** Clarify intent, write user stories, NFRs, risks, units, and bolts.
- **Phase 2 (Construction):** Produce architecture, domain design, logical design, and code.
- **Phase 3 (Operations):** Define deployment, observability, and runbooks.

Lifecycle documentation and AI-DLC artifacts must live in `docs/` with the phase-specific folders. Implementation code and tests must live in approved runtime and test folders such as `src/` and `tests/`.

---

## Placeholder Notice

This template intentionally avoids domain-specific content. Replace all placeholders and examples before real work begins.

This template is intended to be updated and improved regularly. Comments and suggestions are welcome.
