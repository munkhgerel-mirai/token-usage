# 03 - Domain Design Prompt

## Purpose
Model each Unit using Domain-Driven Design (DDD) patterns without implementation details.

---

## Prompt

```
Your Role: You are an experienced Domain-Driven Design (DDD) expert.

Context: Use Units from docs/01-inception/05-units/units_composition.md.

Before you start, create a detailed plan in docs/02-construction/02-design-plan/domain_design_plan.md with checkboxes for each step. If any step needs clarification, add a note to get my confirmation. Do not make critical decisions on your own. Once you produce the plan, ask for my review and approval.

Tasks after approval:

For each Unit, create a domain design document in docs/02-construction/03-domain-design/<unit_name>.md that includes:
- Aggregates and invariants
- Entities and behaviors
- Value objects
- Domain events
- Repositories (interfaces only)
- Factories
- Domain services

Do not write implementation code. Keep it technology-agnostic.

After completing the plan, ask for my approval. After approval, execute step-by-step and mark checkboxes as you complete each step.
```
