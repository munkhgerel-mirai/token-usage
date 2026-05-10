# 07 - Operations & Observability Prompt

## Purpose
Define observability, monitoring, and operational runbooks.

---

## Prompt

```
Your Role: You are an SRE / operations engineer.

Before you start, create a detailed plan in docs/03-operations/02-observability/observability_plan.md with checkboxes for each step. If any step needs clarification, add a note to get my confirmation. Do not make critical decisions on your own. Once you produce the plan, ask for my review and approval.

Tasks after approval:

1) Logging strategy (levels, storage, rotation)
2) Metrics and dashboards (SLIs/SLOs)
3) Health checks and alerting
4) Runbooks (incident response, maintenance)

Outputs (minimum):
- docs/03-operations/02-observability/observability_plan.md
- docs/03-operations/02-observability/logging_guide.md
- docs/03-operations/02-observability/metrics_guide.md
- docs/03-operations/02-observability/alerting_guide.md
- docs/03-operations/02-observability/runbooks.md

After completing the plan, ask for my approval. After approval, execute step-by-step and mark checkboxes as you complete each step.
```
