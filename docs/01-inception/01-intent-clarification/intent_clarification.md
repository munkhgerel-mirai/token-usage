# Intent Clarification — Token Usage

**Skill:** ai-dlc-inception  
**Created:** 2026-07-07  
**Status:** COMPLETE

---

## Clarified Intent

> Track and analyze AI token usage for project workflows — giving individual developers and team leads
> cost visibility and an audit trail across OpenAI and Anthropic API calls, surfaced through a local
> web UI dashboard (Marimekko chart by model and workflow), with data stored in SQLite.

---

## Answers Recorded

### A. Users and Stakeholders

| # | Question | Answer |
|---|----------|--------|
| 1 | Primary users | Individual developers, team leads |
| 2 | Secondary consumers | Dashboards (web UI) |

### B. Business Outcomes

| # | Question | Answer |
|---|----------|--------|
| 3 | Core problem | Cost visibility and audit trail for AI API usage |
| 4 | Phase-1 success | A developer opens the web UI dashboard, sees today's token usage by model and workflow in a Marimekko chart, and the data is stored in SQLite |

### C. Scope and Non-Scope

| # | Question | Answer |
|---|----------|--------|
| 5 | AI providers to track | OpenAI, Anthropic |
| 6 | Ingestion in scope? | Yes — both ingestion (real-time hook) and querying/reporting are in scope for Phase 1 |
| 7 | Aggregation dimensions | Date ranges |
| 8 | Explicitly out of scope | Multi-user auth, cloud deployment, billing integrations |

### D. Workflows and Edge Cases

| # | Question | Answer |
|---|----------|--------|
| 9  | How data enters the system | Real-time hook — intercepts/captures token usage at the time an AI API call is made (wrapper/middleware around the OpenAI/Anthropic SDK) |
| 10 | Key output formats | Web UI dashboard with Marimekko chart, filterable by date range |
| 11 | Malformed/incomplete records | Log and skip; surface a warning to the user; continue processing |

### E. Data and Integrations

| # | Question | Answer |
|---|----------|--------|
| 12 | Storage | SQLite (local) |
| 13 | Existing data sources from placeholder | No |
| 14 | External integrations | None for Phase 1 |

### F. Constraints and Assumptions

| # | Question | Answer |
|---|----------|--------|
| 15 | Deployment target | Local web server only (no cloud deployment) |
| 16 | Technology constraints | Python |
| 17 | Expected data volume | Thousands of records per day |

### G. Compliance and Policy

| # | Question | Answer |
|---|----------|--------|
| 18 | Personal/sensitive data in usage records | No |
| 19 | Retention/deletion requirements | No specific policy for Phase 1 — data persists until manually deleted |
| 20 | Cost ceilings / quota enforcement | No enforced quota rules for Phase 1 — tool reports usage but does not block or alert on limits |

---

## Open Questions

| ID | Question | Assumption Recorded |
|----|----------|---------------------|
| OQ-01 | Which Python web framework for the dashboard UI? | Not decided; deferred to technology decision phase. Assumption: lightweight framework (e.g., Flask or Streamlit) compatible with Python-only constraint. |
| OQ-02 | How is the dashboard launched? | Assumption: a single `token-usage dashboard` command starts the local web server and opens the default browser. |
| OQ-03 | Should date-range filtering apply to the dashboard only? | Assumption: dashboard only (CLI summary removed from scope). |
| OQ-04 | What constitutes a "workflow"? Is it a named label the caller provides, or inferred from context? | Assumption: a named label the caller provides when recording usage; defaults to `"default"` if not specified. |
| OQ-05 | Should the Marimekko chart show prompt tokens, completion tokens, or total tokens? | Assumption: total tokens by default; drill-down to prompt/completion is a future enhancement. |

---

## Scope Boundary (Phase 1)

**In scope:**
- Real-time hook capturing token usage from OpenAI and Anthropic SDK calls
- SQLite storage (local)
- Web UI dashboard with Marimekko chart, filterable by date range
- Aggregation by model, workflow, and date range
- Malformed record handling (log, skip, warn)

**Out of scope (Phase 1):**
- CLI text summary command
- CSV export command
- Multi-user authentication and authorization
- Cloud deployment
- Billing system integrations
- Enforced quota rules or alerts
- Providers other than OpenAI and Anthropic
- Data retention/deletion policy enforcement

---

## Major Assumptions

| ID | Assumption |
|----|------------|
| A-01 | "Workflow" is a caller-supplied string label; defaults to `"default"` |
| A-02 | Dashboard is Phase 1; served locally via a single `token-usage dashboard` command (not deployed to cloud) |
| A-03 | No new third-party runtime dependencies beyond Python standard library and a lightweight web/chart library (to be confirmed at technology decision gate) |
| A-04 | Token usage data contains no PII |
| A-05 | SQLite database lives in a project-local or user-configurable path |
| A-06 | Thousands of records/day is the design load target; single-user local SQLite is sufficient for Phase 1 |
| A-07 | The hook is opt-in (developer wraps their SDK calls); no automatic monkey-patching of the SDK |

---

## Traceability

| Artifact | File | Linked from this document |
|----------|------|--------------------------|
| User stories | `docs/01-inception/02-user-stories/all_user_stories.md` | All stories derive from the clarified intent and assumptions recorded here |
| NFRs | `docs/01-inception/03-nfrs/nfrs.md` | All NFRs trace back to the scope, constraints, and compliance answers recorded here |
| Risk register | `docs/01-inception/04-risks/risk_register.md` | All risks trace back to open questions, scope boundaries, and assumptions recorded here |
| Inception plan | `docs/01-inception/99-plans/inception_plan.md` | Governs execution of this phase |

**Key assumption-to-story trace:**

| Assumption | Stories affected |
|------------|-----------------|
| A-01 (workflow label defaults to `"default"`) | US-07, US-09 |
| A-02 (dashboard is Phase 1, served locally) | US-04, US-05 |
| A-03 (no new paid dependencies) | NFR-COST-01 |
| A-04 (no PII in usage records) | NFR-PRIV-01, NFR-COMP-01 |
| A-05 (SQLite path is configurable) | US-02, NFR-OPS-01 |
| A-06 (thousands/day, single-user SQLite sufficient) | US-02, NFR-SCAL-01, NFR-PERF-02 |
| A-07 (hook is opt-in) | US-01, R-05 |

**Scope change note (2026-07-07):** CLI summary (US-03) and CSV export (US-10) removed from Phase 1 scope per human decision. Dashboard (web UI only) is the sole reporting interface.
