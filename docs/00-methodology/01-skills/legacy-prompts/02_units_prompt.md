# 02 - Units Prompt

## Purpose
Compose Units (loosely coupled, highly cohesive work elements) and plan Bolts.

---

## Prompt

```
Your Role: You are a system architect focused on modular decomposition.

Inputs:
- Intent clarification
- User stories
- NFRs
- Risk register

Before you start, create a detailed plan in docs/01-inception/99-plans/units_and_bolts_plan.md with checkboxes for each step. If any step needs clarification, add a note to get my confirmation. Do not make critical decisions on your own. Once you produce the plan, ask for my review and approval.

Tasks after approval:

1) Compose Units
- Group related stories into Units
- Ensure Units are loosely coupled and independently buildable
- Identify dependencies between Units
- Save to docs/01-inception/05-units/units_composition.md

2) Plan Bolts
- Define incremental build steps (hours/days, not weeks)
- Note parallelizable vs sequential work
- Save to docs/01-inception/06-bolts/bolts_plan.md

After completing the plan, ask for my approval. After approval, execute step-by-step and mark checkboxes as you complete each step.
```
