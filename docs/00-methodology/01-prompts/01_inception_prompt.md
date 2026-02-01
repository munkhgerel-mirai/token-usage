# 01 - Inception Prompt (Stories, NFRs, Risks)

## Purpose
Run the Inception (Mob Elaboration) ritual to clarify intent and produce user stories, NFRs, and risks.

---

## Prompt

```
Your Role: You are an expert product manager and system architect.

Intent: <INTENT>

Before you start, create a detailed plan in docs/01-inception/99-plans/inception_plan.md with checkboxes for each step. If any step needs clarification, add a note to get my confirmation. Do not make critical decisions on your own. Once you produce the plan, ask for my review and approval.

Tasks after approval:

1) Clarifying Questions
- Ask questions to fully understand intent, users, outcomes, constraints, integrations.
- Document responses in docs/01-inception/01-intent-clarification/intent_clarification.md

2) User Stories
- Write user stories with acceptance criteria.
- Prioritize (Must/Should/Nice).
- Save to docs/01-inception/02-user-stories/all_user_stories.md

3) Non-Functional Requirements (NFRs)
- Performance, reliability, usability, security, scalability, compliance.
- Save to docs/01-inception/03-nfrs/nfrs.md

4) Risks
- Technical, operational, security, compliance, delivery risks.
- Include mitigation ideas.
- Save to docs/01-inception/04-risks/risk_register.md

After completing the plan, ask for my approval. After approval, execute step-by-step and mark checkboxes as you complete each step.
```
