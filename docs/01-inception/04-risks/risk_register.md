# Risk Register — Token Usage

**Skill:** ai-dlc-inception  
**Created:** 2026-07-07  
**Status:** COMPLETE  
**Linked intent:** `docs/01-inception/01-intent-clarification/intent_clarification.md`

---

## Risk Classification

| Likelihood | Impact | Rating |
|------------|--------|--------|
| High + High | — | Critical |
| High + Medium / Medium + High | — | High |
| Medium + Medium / Low + High | — | Medium |
| Low + Medium / Low + Low | — | Low |

---

## Summary

| ID | Category | Title | Likelihood | Impact | Rating |
|----|----------|-------|------------|--------|--------|
| R-01 | Technical | SQLite write contention under high call volume | Medium | Medium | Medium |
| R-02 | Technical | Provider SDK interface changes break the hook | Medium | High | High |
| R-03 | Technical | Marimekko chart library immaturity or lack of maintenance | Medium | Medium | Medium |
| R-04 | Technical | Hook overhead exceeds NFR-PERF-03 target | Low | High | Medium |
| R-05 | Product / Scope | "Workflow" label convention not adopted by developers | High | Medium | High |
| R-06 | Product / Scope | Phase-1 scope expands to include additional providers mid-construction | Medium | Medium | Medium |
| R-07 | Product / Scope | Dashboard UX does not meet team lead expectations for Marimekko readability | Medium | Medium | Medium |
| R-08 | Security | SQLite file readable by other local processes or users | Low | Medium | Low |
| R-09 | Security | Prompt/completion content accidentally captured in error logs | Low | High | Medium |
| R-10 | Operational | SQLite database grows unbounded and degrades performance | Medium | Medium | Medium |
| R-11 | Delivery | Web framework technology decision delayed, blocking dashboard construction | Low | High | Medium |
| R-12 | Delivery | Placeholder filenames and structure cleanup not completed before construction starts | Low | Low | Low |

---

## Risk Details

### R-01 — SQLite write contention under high call volume

| Field | Value |
|-------|-------|
| Category | Technical |
| Likelihood | Medium |
| Impact | Medium |
| Rating | Medium |
| Description | Thousands of records per day may arrive in bursts (e.g., a tight loop of API calls). SQLite's default write locking may cause hook write timeouts or serialisation delays, violating NFR-PERF-03. |
| Mitigation | Use WAL (Write-Ahead Logging) mode for the SQLite connection. Implement a non-blocking write queue in the hook so API call latency is not directly tied to DB write completion. Benchmark during construction (NFR-PERF-03). |
| Linked NFRs | NFR-PERF-03, NFR-REL-02 |
| Linked stories | US-01, US-02 || Owner | Construction phase |
| Review trigger | If benchmark shows p95 hook overhead > 30 ms |

---

### R-02 — Provider SDK interface changes break the hook

| Field | Value |
|-------|-------|
| Category | Technical |
| Likelihood | Medium |
| Impact | High |
| Rating | High |
| Description | OpenAI and Anthropic Python SDKs release breaking changes periodically. A change to how usage data is returned in the API response would silently break token capture or cause runtime errors. |
| Mitigation | Isolate provider-specific parsing behind adapter interfaces (NFR-MAINT-01). Pin SDK dependency versions in `pyproject.toml` or `requirements.txt`. Add integration tests that assert usage fields are present and correctly typed. Add a CI check that runs on dependency updates. |
| Linked NFRs | NFR-MAINT-01, NFR-REL-01 |
| Linked stories | US-01 |
| Owner | Construction phase; ongoing maintenance |
| Review trigger | On any provider SDK version bump |

---

### R-03 — Marimekko chart library immaturity or lack of maintenance

| Field | Value |
|-------|-------|
| Category | Technical |
| Likelihood | Medium |
| Impact | Medium |
| Rating | Medium |
| Description | Marimekko (mosaic) charts are not natively supported in all Python charting libraries. Available options may be immature, poorly documented, or unmaintained, increasing implementation complexity. |
| Mitigation | Evaluate chart library options at the technology decision gate (OQ-01). If no suitable library exists, implement the Marimekko chart using a lower-level library (e.g., matplotlib, Plotly with custom traces, or a JavaScript charting library in the web UI). Document the decision in an ADR. |
| Linked NFRs | NFR-PERF-02, NFR-USE-02 |
| Linked stories | US-04 |
| Owner | Technology decision gate |
| Review trigger | Before construction of the dashboard component begins |

---

### R-04 — Hook overhead exceeds NFR-PERF-03 target

| Field | Value |
|-------|-------|
| Category | Technical |
| Likelihood | Low |
| Impact | High |
| Rating | Medium |
| Description | Synchronous SQLite writes inside the hook execution path may add more than 50 ms per call, especially on slower disks or under write contention (see R-01). Developers would notice the slowdown and remove the hook. |
| Mitigation | Use asynchronous or non-blocking write strategy (background thread or queue). Set a write timeout and skip-with-warning if the timeout is exceeded. Benchmark early in construction. |
| Linked NFRs | NFR-PERF-03, NFR-REL-01 |
| Linked stories | US-01 |
| Owner | Construction phase |
| Review trigger | First benchmark run of hook write path |

---

### R-05 — "Workflow" label convention not adopted by developers

| Field | Value |
|-------|-------|
| Category | Product / Scope |
| Likelihood | High |
| Impact | Medium |
| Rating | High |
| Description | If developers do not consistently pass a workflow label when using the hook, the majority of records will carry the `"default"` label, making workflow-level breakdowns in the dashboard meaningless. |
| Mitigation | Make the workflow label prominent in the hook's API signature and documentation. Provide examples for common patterns (e.g., per-feature, per-script). Consider a linter warning or CLI report that flags the proportion of `"default"` records. |
| Linked NFRs | NFR-USE-01 |
| Linked stories | US-07, US-09 |
| Owner | Construction phase (API design); adoption |
| Review trigger | First usage report showing >80 % of records with `"default"` label |

---

### R-06 — Phase-1 scope expands to include additional providers mid-construction

| Field | Value |
|-------|-------|
| Category | Product / Scope |
| Likelihood | Medium |
| Impact | Medium |
| Rating | Medium |
| Description | Stakeholders may request Google Gemini, AWS Bedrock, or other providers before Phase 1 is complete, destabilising the construction plan. |
| Mitigation | Provider adapter isolation (NFR-MAINT-01) ensures additional providers can be added without core changes. Defer new providers explicitly to Phase 2 via this risk register. Any scope change must be approved via an addendum plan. |
| Linked NFRs | NFR-MAINT-01 |
| Linked stories | US-01 |
| Owner | Product Owner; phase boundary |
| Review trigger | Any request to add a provider before Phase 1 is complete |

---

### R-07 — Dashboard UX does not meet team lead expectations for Marimekko readability

| Field | Value |
|-------|-------|
| Category | Product / Scope |
| Likelihood | Medium |
| Impact | Medium |
| Rating | Medium |
| Description | Marimekko charts can be difficult to read when there are many small segments. If there are many workflows or models with small token counts, the chart becomes cluttered and loses interpretability. |
| Mitigation | Implement an "other" bucket for segments below a configurable threshold. Add tooltips with exact values (US-04 AC3). Conduct a UX review with a team lead before construction sign-off. |
| Linked NFRs | NFR-USE-02 |
| Linked stories | US-04, US-05 |
| Owner | Construction phase (design review) |
| Review trigger | UX review of dashboard prototype |

---

### R-08 — SQLite file readable by other local processes or users

| Field | Value |
|-------|-------|
| Category | Security |
| Likelihood | Low |
| Impact | Medium |
| Rating | Low |
| Description | On a shared development machine, other local users or processes could read the SQLite file, exposing workflow names and API usage patterns. Usage data contains no PII (confirmed), but workflow names could reveal internal project structure. |
| Mitigation | Document that the DB file should be stored in a user-owned directory (e.g., `~/.token-usage/`) with appropriate file permissions. Provide guidance in the README. Encryption at rest is deferred to Phase 2. |
| Linked NFRs | NFR-SEC-01 |
| Linked stories | US-02 |
| Owner | Construction phase (default path choice) |
| Review trigger | If the tool is used in a shared or multi-user environment |

---

### R-09 — Prompt/completion content accidentally captured in error logs

| Field | Value |
|-------|-------|
| Category | Security |
| Likelihood | Low |
| Impact | High |
| Rating | Medium |
| Description | Error handling code that logs the full API response object could inadvertently capture prompt or completion text in stderr or log files, even though the DB schema excludes it. |
| Mitigation | Code review policy: error handlers must log only metadata fields (provider, model, status code, error type) — never the raw API response body. Enforce via code review checklist and automated test asserting log output contains no completion text. |
| Linked NFRs | NFR-PRIV-01, NFR-SEC-01 |
| Linked stories | US-01, US-06 |
| Owner | Construction phase (code review gate) |
| Review trigger | Any change to error handling or logging code |

---

### R-10 — SQLite database grows unbounded and degrades performance

| Field | Value |
|-------|-------|
| Category | Operational |
| Likelihood | Medium |
| Impact | Medium |
| Rating | Medium |
| Description | With no retention policy for Phase 1, the SQLite database grows indefinitely. At thousands of records per day, query performance may degrade noticeably within months. |
| Mitigation | Index the `timestamp` column at creation time to keep date-range queries fast (supports NFR-PERF-01 and NFR-SCAL-01). Document a manual prune procedure as a Phase 1 operational note. Automated retention is deferred to Phase 2. |
| Linked NFRs | NFR-PERF-01, NFR-PERF-02, NFR-SCAL-01 |
| Linked stories | US-02, US-04 |
| Owner | Construction phase (schema design); operations |
| Review trigger | DB size exceeds 500 MB or query time exceeds NFR targets |

---

### R-11 — Web framework technology decision delayed, blocking dashboard construction

| Field | Value |
|-------|-------|
| Category | Delivery |
| Likelihood | Low |
| Impact | High |
| Rating | Medium |
| Description | The web framework for the dashboard (OQ-01) is unresolved. If the technology decision gate is not completed before construction begins, the dashboard component will be blocked. |
| Mitigation | Complete the technology decision (framework + Marimekko chart library) as the first task of the construction phase, before any dashboard implementation begins. Record the decision in an ADR. |
| Linked NFRs | NFR-COST-01, NFR-MAINT-01 |
| Linked stories | US-04 |
| Owner | Technology decision gate (start of construction) |
| Review trigger | Construction phase kick-off |

---

### R-12 — Placeholder filenames not cleaned up before construction starts

| Field | Value |
|-------|-------|
| Category | Delivery |
| Likelihood | Low |
| Impact | Low |
| Rating | Low |
| Description | The existing `src/placeholder_app.py` and `tests/test_placeholder.py` filenames were retained in a prior slice. If construction begins without renaming them, new modules may be built alongside confusingly named files. |
| Mitigation | Include a filename cleanup task as an explicit first step of the construction plan. This is a low-risk cosmetic issue but should be resolved before significant construction work is added. |
| Linked NFRs | NFR-MAINT-01 |
| Linked stories | — |
| Owner | Start of construction phase |
| Review trigger | Construction plan approval |

---

## Traceability

**Intent:** All risks trace to the clarified intent, scope boundaries, and open questions in `docs/01-inception/01-intent-clarification/intent_clarification.md`.

| Risk | Root cause in intent clarification | Stories exposed | NFRs exposed |
|------|------------------------------------|-----------------|--------------|
| R-01 | A-06 (thousands/day volume) | US-01, US-02 | NFR-PERF-03, NFR-REL-02 |
| R-02 | Q5 (OpenAI/Anthropic dependency) | US-01 | NFR-MAINT-01, NFR-REL-01 |
| R-03 | OQ-01 (framework TBD), Q10 (Marimekko) | US-04 | NFR-PERF-02, NFR-USE-02 |
| R-04 | A-06 (volume), Q15 (local CLI) | US-01 | NFR-PERF-03, NFR-REL-01 |
| R-05 | A-01 (workflow label opt-in), A-07 (hook opt-in) | US-07, US-09 | NFR-USE-01 |
| R-06 | Q5 (providers scoped to 2), Q8 (out of scope open) | US-01 | NFR-MAINT-01 |
| R-07 | Q10 (Marimekko), OQ-05 (total tokens) | US-04, US-05 | NFR-USE-02 |
| R-08 | Q12 (local SQLite), Q18 (no PII but workflow names) | US-02 | NFR-SEC-01 |
| R-09 | A-04 (no PII in DB), error handling scope | US-01, US-06 | NFR-PRIV-01, NFR-SEC-01 |
| R-10 | Q19 (no retention policy), A-06 (volume) | US-02, US-04 | NFR-PERF-01, NFR-SCAL-01 |
| R-11 | OQ-01 (framework TBD) | US-04 | NFR-COST-01, NFR-MAINT-01 |
| R-12 | Prior session (placeholder filenames retained) | — | NFR-MAINT-01 |
