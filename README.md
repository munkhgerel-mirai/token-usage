# Token Usage

Token Usage tracks and analyzes AI token usage for project workflows.

This repository is governed with the AI-Driven Development Lifecycle (AI-DLC). Planning, validation, session logs, and lifecycle artifacts live under `docs/` and `session-logs/`; runtime code and tests live under `src/` and `tests/`.

## Current Status

- **Phase:** Setup
- **Status:** Setup validated; project intent and project role confirmed
- **Confirmed intent:** Track and analyze AI token usage for project workflows.
- **Template baseline:** AI-DLC template `v0.2.1`

The repository is ready for the next approved AI-DLC step, subject to the remaining setup follow-ups in `PROJECT_STATUS.md`.

## Start Here

1. Read `AGENTS.md` for the operating rules.
2. Read `PROJECT_STATUS.md` for current status, decisions, risks, and next steps.
3. Review `docs/00-methodology/setup_validation.md` for setup readiness evidence.
4. Use the appropriate skill from `docs/00-methodology/01-skills/`.
5. Create or update a checkbox plan in the correct phase folder before execution.
6. Record session work in `session-logs/`.

## Repository Layout

```text
.
├── AGENTS.md
├── PROJECT_STATUS.md
├── README.md
├── ai-dlc-paper.md
├── docs/
│   ├── 00-methodology/
│   ├── 01-inception/
│   ├── 02-construction/
│   └── 03-operations/
├── session-logs/
├── src/
└── tests/
```

## AI-DLC Workflow

- **Setup:** Validate repository structure, template metadata, placeholders, git readiness, and project identity.
- **Inception:** Clarify intent, user stories, NFRs, risks, Units, and Bolts.
- **Construction:** Produce architecture, domain design, logical design, implementation, and tests.
- **Operations:** Define deployment readiness, rollback, observability, alerts, and runbooks.

Every AI-DLC task should follow the plan-first workflow described in `AGENTS.md`: write a checkbox plan, get approval, execute one checkbox at a time, verify, then update status and session logs.

## Project Artifacts

- `docs/00-methodology/setup_validation.md` records setup readiness.
- `docs/02-construction/02-design-plan/setup_plan.md` records setup and validation decisions.
- `session-logs/` records working sessions.
- `.ai-dlc-template.yml` and `.copier-answers.yml` record the applied AI-DLC template metadata.
- `.gitignore` contains reviewed local cache, environment, and OS-noise ignore entries.

## Development Notes

The current app and test files contain working Token Usage behavior. Their filenames still retain the original starter names and can be renamed in a separately approved structure cleanup.

Before pushing, review the git remote because this workspace was created from the AI-DLC template source.
