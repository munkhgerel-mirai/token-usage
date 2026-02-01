# AI-DLC Project Template

A clean, reusable starter repository for the **AI-Driven Development Lifecycle (AI-DLC)**. Use this template to kick off any AI-DLC project with a consistent folder structure, prompt pack, and approval-gated workflow.

This template is intended to be updated and improved regularly. Comments and suggestions are very welcome.

---

## What This Template Provides

- AI-DLC phase scaffolding (Inception -> Construction -> Operations)
- Prompt pack that enforces plan-first + approval gates
- Example artifacts for each phase
- Minimal code skeleton only (no business logic)

---

## Quick Start

1. **Clone and rename** this repository.
2. **Replace placeholders** like `<PROJECT_NAME>` and `<INTENT>`.
3. **Read** `AGENT.md` and `PROJECT_STATUS.md` to understand how progress is tracked.
4. **Start the agent** and let it read the required docs.
5. **Begin the workflow:** agent proposes → human validates → agent executes → human approves.

---

## Repository Structure (Template)

```
ai_dlc_template/
├── AGENT.md
├── PROJECT_STATUS.md
├── TEMPLATE_CHECKLIST.md
├── ai-dlc-paper.md
├── docs/
│   ├── 00-methodology/
│   │   └── 01-prompts/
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

- **Phase 0 (Setup):** Use the setup prompt to validate structure and tooling.
- **Phase 1 (Inception):** Clarify intent, write user stories, NFRs, risks, units, and bolts.
- **Phase 2 (Construction):** Produce architecture, domain design, logical design, and code.
- **Phase 3 (Operations):** Define deployment, observability, and runbooks.

All artifacts must live in `docs/` with the phase-specific folders.

---

## Placeholder Notice

This template intentionally avoids domain-specific content. Replace all placeholders and examples before real work begins.

---

## License

Add your preferred license file for this repository.
