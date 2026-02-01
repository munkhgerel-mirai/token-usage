# AI-DLC Project Template

A simple starter repo for the **AI-Driven Development Lifecycle (AI-DLC)**. Clone it, replace the placeholders, and you get a ready-made structure, prompt pack, and the central `AGENT.md` guide to kick off any AI-DLC project. The workflow is approval-gated: agent proposes → humans validate → agent executes -> Humans oversee.

This template is intended to be updated and improved regularly. Comments and suggestions are welcome.

---

## What This Template Provides

- A ready-made folder structure for all AI-DLC phases
- Prompts that enforce plan-first and human approval gates
- `AGENT.md` that ties the workflow together
- Example template documents for each phase
- Minimal placeholder code and tests you can replace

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
