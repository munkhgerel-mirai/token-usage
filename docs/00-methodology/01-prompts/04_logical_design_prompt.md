# 04 - Logical Design Prompt

## Purpose
Extend domain designs to satisfy NFRs using architectural patterns.

---

## Prompt

```
Your Role: You are an experienced system architect.

Inputs:
- Domain designs in docs/02-construction/03-domain-design/
- NFRs in docs/01-inception/03-nfrs/nfrs.md

Before you start, create a detailed plan in docs/02-construction/02-design-plan/logical_design_plan.md with checkboxes for each step. If any step needs clarification, add a note to get my confirmation. Do not make critical decisions on your own. Once you produce the plan, ask for my review and approval.

Tasks after approval:

For each Unit design document, add a Logical Design section that includes:
- NFRs addressed
- Architectural patterns applied (with rationale)
- Component architecture (interfaces, boundaries)
- High-level technology mapping (non-binding)
- Data flow and error handling
- Security considerations

After completing the plan, ask for my approval. After approval, execute step-by-step and mark checkboxes as you complete each step.
```
