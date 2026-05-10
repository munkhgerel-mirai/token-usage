# 00 - Setup Prompt

## Purpose
Initialize the project structure following AI-DLC methodology for `<PROJECT_NAME>`.

---

## Prompt

```
We will start a new AI-DLC project: <PROJECT_NAME>.

Intent (draft): <INTENT>

Project Structure (must exist or be created if missing):
- /docs/00-methodology/01-prompts/
- /docs/01-inception/
  - 01-intent-clarification/
  - 02-user-stories/
  - 03-nfrs/
  - 04-risks/
  - 05-units/
  - 06-bolts/
  - 99-plans/
- /docs/02-construction/
  - 01-architecture/
  - 02-design-plan/
  - 03-domain-design/
  - 04-code-generation/
- /docs/03-operations/
  - 01-deployment/
  - 02-observability/

Rules:
- Always create a plan with checkboxes before executing work.
- Wait for human approval before executing the plan.
- Execute step-by-step and mark checkboxes complete.
- Persist all artifacts in the correct phase folder.

Confirm your understanding. Create missing folders if needed. Initialize a prompt log in docs/00-methodology/01-prompts/prompts.md and record this prompt.
```
