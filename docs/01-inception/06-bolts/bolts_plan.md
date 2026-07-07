# Bolts Plan — Token Usage

**Skill:** ai-dlc-units  
**Created:** 2026-07-07  
**Status:** COMPLETE  
**Linked units:** `docs/01-inception/05-units/units_composition.md`

---

## Summary

| Bolt ID | Unit | Title | Duration | Parallel Status |
|---------|------|-------|----------|----------------|
| B-01 | U-03 | Provider Adapter Skeleton + OpenAI Adapter | 1-2 h | Parallel with B-02, B-05 |
| B-02 | U-01 | SQLite Storage Layer | 2-3 h | Parallel with B-01, B-05 |
| B-03 | U-01 | Real-Time Hook + Malformed Record Handling | 3-4 h | Sequential after B-01, B-02 |
| B-04 | U-03 | Anthropic Adapter | 1-2 h | Parallel with B-03 or sequential after B-01 |
| B-05 | U-02 | Technology Decision Gate | 1-2 h | Parallel with B-01, B-02 |
| B-06 | U-02 | Dashboard Data Query Layer | 2-3 h | Sequential after B-02, B-05 |
| B-07 | U-02 | Marimekko Chart Component | 3-4 h | Sequential after B-05; parallel with B-06 |
| B-08 | U-02 | Dashboard Web Server + Date Filter | 3-4 h | Sequential after B-06, B-07 |
| B-09 | All | End-to-End Validation + NFR Verification | 2-3 h | Sequential after all |

**Estimated critical path:** B-01 → B-03 → B-06 → B-08 → B-09 (~14 h focused work)  
**Estimated total (single developer, sequential):** ~19-27 h  
**Estimated total (parallel where possible):** ~14-18 h

---

## B-01 — Provider Adapter Skeleton + OpenAI Adapter

| Field | Value |
|-------|-------|
| Unit | U-03 — Provider Adapters |
| Goal | Define the common adapter interface and implement the OpenAI adapter so that the hook in B-03 has a stable contract to code against |
| Included stories | US-01 (OpenAI provider-specific parsing logic) |
| Expected artifacts | `src/adapters/base.py` — abstract adapter interface; `src/adapters/openai_adapter.py` — OpenAI implementation; unit tests asserting correct field extraction from a mock API response |
| Dependencies | None |
| Validation method | Unit tests pass: adapter extracts `prompt_tokens`, `completion_tokens`, `total_tokens`, `model` from a mocked OpenAI response; raises `AdapterError` on missing usage data |
| Parallel status | **Parallel** — can run concurrently with B-02 and B-05 |
| Risks addressed | R-02 (SDK isolation), R-06 (future provider scope) |
| NFRs addressed | NFR-MAINT-01 |

---

## B-02 — SQLite Storage Layer

| Field | Value |
|-------|-------|
| Unit | U-01 — Token Capture Infrastructure |
| Goal | Implement DB schema creation, atomic record write, configurable path, and WAL mode so that the hook in B-03 has a durable, low-latency storage backend |
| Included stories | US-02 (Store usage records in SQLite) |
| Expected artifacts | `src/storage.py` — DB init, schema creation, record write; `src/schema.sql` or inline DDL; unit and integration tests covering schema auto-creation, configurable path via `TOKEN_USAGE_DB` env var, atomic write, and WAL mode |
| Dependencies | None |
| Validation method | Tests pass: DB created at configurable path; record written with all required fields; `PRAGMA integrity_check` passes after write; WAL mode confirmed; p95 write time benchmark ≤ 50 ms for 1 000 sequential writes |
| Parallel status | **Parallel** — can run concurrently with B-01 and B-05 |
| Risks addressed | R-01 (write contention — WAL mode), R-08 (default path in user-owned dir), R-10 (timestamp index created at schema init) |
| NFRs addressed | NFR-REL-02, NFR-OPS-01, NFR-SCAL-01 |

---

## B-03 — Real-Time Hook + Malformed Record Handling

| Field | Value |
|-------|-------|
| Unit | U-01 — Token Capture Infrastructure |
| Goal | Implement the hook wrapper that intercepts SDK calls, uses the adapter to extract usage, attaches a workflow label, writes to storage, and handles malformed records gracefully — all without ever raising into the caller's process |
| Included stories | US-01 (Record token usage), US-06 (Handle malformed records), US-07 (Workflow label) |
| Expected artifacts | `src/hook.py` — hook context manager or decorator for OpenAI and Anthropic; unit tests covering successful capture, missing usage data (skip + warn), configuration error, malformed record (skip + warn + continue), workflow label defaulting to `"default"` |
| Dependencies | B-01 (adapter interface), B-02 (storage layer) |
| Validation method | Unit tests pass for all acceptance criteria of US-01, US-06, US-07; integration test shows a hook-wrapped OpenAI call writes a complete record to SQLite; test confirms no exception propagates to caller on DB failure; p95 hook overhead benchmark ≤ 50 ms (NFR-PERF-03) |
| Parallel status | **Sequential** after B-01 and B-02 |
| Risks addressed | R-04 (hook overhead benchmark), R-09 (code review: no raw response in logs) |
| NFRs addressed | NFR-PERF-03, NFR-REL-01, NFR-SEC-01, NFR-PRIV-01, NFR-OPS-02 |

---

## B-04 — Anthropic Adapter

| Field | Value |
|-------|-------|
| Unit | U-03 — Provider Adapters |
| Goal | Implement the Anthropic adapter following the interface defined in B-01 |
| Included stories | US-01 (Anthropic provider-specific parsing logic) |
| Expected artifacts | `src/adapters/anthropic_adapter.py` — Anthropic implementation; unit tests asserting correct field extraction from a mocked Anthropic response |
| Dependencies | B-01 (adapter interface defined) |
| Validation method | Unit tests pass: adapter extracts all required fields from a mocked Anthropic response; raises `AdapterError` on missing usage data; hook integration test with Anthropic adapter passes |
| Parallel status | **Parallel with B-03** (both depend on B-01 but not on each other); or sequential after B-01 if single developer |
| Risks addressed | R-02 (Anthropic SDK isolation) |
| NFRs addressed | NFR-MAINT-01 |

---

## B-05 — Technology Decision Gate

| Field | Value |
|-------|-------|
| Unit | U-02 — Dashboard Visualisation |
| Goal | Resolve OQ-01: evaluate web framework options (Flask, FastAPI, Streamlit, Dash) and Marimekko chart library options; document trade-offs; obtain human approval on the selected stack |
| Included stories | Addresses R-11, OQ-01 |
| Expected artifacts | `docs/02-construction/01-architecture/technology_decisions.md` — evaluation matrix with options, trade-offs, and selected stack; human approval recorded |
| Dependencies | None |
| Validation method | Document produced with at least 2 evaluated options per decision; human explicitly approves the chosen framework and chart library before B-06 or B-07 begin |
| Parallel status | **Parallel** — can run concurrently with B-01 and B-02 |
| Risks addressed | R-03 (chart library maturity), R-11 (tech decision blocking dashboard) |
| NFRs addressed | NFR-COST-01 (confirm no paid deps), NFR-MAINT-01 (framework coupling) |

---

## B-06 — Dashboard Data Query Layer

| Field | Value |
|-------|-------|
| Unit | U-02 — Dashboard Visualisation |
| Goal | Implement the query logic that aggregates token usage by model, workflow, and date range from SQLite, meeting the NFR-PERF-01 target |
| Included stories | US-08 (Aggregated by model), US-09 (Aggregated by workflow), US-05 (date range filter — query side) |
| Expected artifacts | `src/queries.py` — aggregation queries for model, workflow, and date range; unit tests with seeded DB; benchmark showing p95 query time ≤ 2 s for 100 k records (NFR-PERF-01) |
| Dependencies | B-02 (DB schema), B-05 (framework chosen — query layer may be framework-specific if ORM is used) |
| Validation method | Tests pass for all acceptance criteria of US-08 and US-09; benchmark with 100 k records confirms NFR-PERF-01 compliance; empty date range returns zero rows without error |
| Parallel status | **Sequential** after B-02 and B-05; can begin as soon as B-02 schema is stable even if B-05 is still in progress if queries are framework-agnostic |
| Risks addressed | R-10 (timestamp index used in queries) |
| NFRs addressed | NFR-PERF-01, NFR-SCAL-01 |

---

## B-07 — Marimekko Chart Component

| Field | Value |
|-------|-------|
| Unit | U-02 — Dashboard Visualisation |
| Goal | Implement the Marimekko chart visualisation using the library selected in B-05, with tooltip support and an "other" bucket for small segments |
| Included stories | US-04 (Marimekko chart render, tooltip) |
| Expected artifacts | `src/chart.py` or equivalent chart module; a rendered HTML/screenshot showing the chart with test data; tooltip confirmed in browser smoke test; "other" bucket logic for segments below threshold |
| Dependencies | B-05 (chart library selected) |
| Validation method | Chart renders correctly with seeded data showing multiple models and workflows; tooltip shows model, workflow, prompt tokens, completion tokens, total tokens; empty-state message shown when no data; "other" bucket appears when segments exceed a configurable count |
| Parallel status | **Sequential** after B-05; **parallel with B-06** (chart component does not depend on live DB queries) |
| Risks addressed | R-03 (library immaturity), R-07 (UX readability) |
| NFRs addressed | NFR-PERF-02, NFR-USE-02 |

---

## B-08 — Dashboard Web Server + Date Filter

| Field | Value |
|-------|-------|
| Unit | U-02 — Dashboard Visualisation |
| Goal | Implement the web server entry point that wires the query layer (B-06) and chart component (B-07) together, adds the date-range picker, and serves the full dashboard — launching with a single command and opening the default browser |
| Included stories | US-04 (dashboard end-to-end), US-05 (date-range picker) |
| Expected artifacts | `src/dashboard.py` (or equivalent entry point); `token-usage dashboard` command launches local server and opens browser within 5 s (NFR-USE-02); date-range picker updates chart; empty-state message shown when no data; browser smoke test passes |
| Dependencies | B-06 (data query layer), B-07 (chart component) |
| Validation method | Browser smoke test: server starts, browser opens, chart renders for today's data, date picker filters chart, empty state shown for out-of-range dates; NFR-USE-02 cold-start time measured |
| Parallel status | **Sequential** after B-06 and B-07 |
| Risks addressed | R-07 (UX review before sign-off) |
| NFRs addressed | NFR-PERF-02, NFR-USE-02, NFR-OPS-02 |

---

## B-09 — End-to-End Validation + NFR Verification

| Field | Value |
|-------|-------|
| Unit | All |
| Goal | Run the full integration test suite, execute NFR benchmarks, verify security and privacy properties, and produce a test results summary |
| Included stories | All active stories (US-01, 02, 04, 05, 06, 07, 08, 09) |
| Expected artifacts | `docs/02-construction/04-code-generation/test_results.md` — E2E test results; benchmark results for NFR-PERF-01, NFR-PERF-02, NFR-PERF-03; secret scan output; schema review confirming no PII fields |
| Dependencies | All prior Bolts (B-01 through B-08) |
| Validation method | All unit, integration, and E2E tests pass; NFR-PERF-01/02/03 benchmarks meet targets; `detect-secrets` or equivalent scan finds zero secrets; `PRAGMA integrity_check` passes on DB after high-volume write test; full workflow (hook → SQLite → dashboard → chart) verified end-to-end |
| Parallel status | **Sequential** — final validation Bolt |
| Risks addressed | All |
| NFRs addressed | All |

---

## Parallel Execution Map

```
┌─────────┐  ┌─────────┐  ┌─────────┐
│  B-01   │  │  B-02   │  │  B-05   │   ← Wave 1 (parallel)
│ Adapter │  │ Storage │  │ TechDec │
│ Skeleton│  │  Layer  │  │  Gate   │
└────┬────┘  └────┬────┘  └────┬────┘
     │             │            │
     ├─────────────┤            │
     ▼             ▼            │
┌─────────┐  ┌─────────┐       │       ← Wave 2 (B-03 sequential; B-04 parallel with B-03)
│  B-03   │  │  B-04   │       │
│  Hook   │  │Anthropic│       │
│Malformed│  │ Adapter │       │
└────┬────┘  └─────────┘       │
     │                         │
     └──────────────┬───────────┘
                    │
          ┌─────────┴──────────┐
          ▼                    ▼
     ┌─────────┐          ┌─────────┐   ← Wave 3 (parallel with each other)
     │  B-06   │          │  B-07   │
     │ Queries │          │ Chart   │
     └────┬────┘          └────┬────┘
          └────────┬───────────┘
                   ▼
              ┌─────────┐               ← Wave 4 (sequential)
              │  B-08   │
              │Dashboard│
              │ Server  │
              └────┬────┘
                   ▼
              ┌─────────┐               ← Wave 5 (sequential)
              │  B-09   │
              │  E2E +  │
              │  NFR    │
              └─────────┘
```

---

## Exit Criteria Checklist (pre-approval)

- [x] All Must stories (US-01, 02, 04, 05, 06) assigned to Bolts
- [x] All Should stories (US-07, 08, 09) assigned to Bolts
- [x] Each Bolt sized for hours/days (not weeks)
- [x] Dependencies between Bolts explicit
- [x] Parallel/sequential assumptions documented
- [x] NFR coverage recorded per Bolt
- [x] Risk coverage recorded per Bolt
- [x] Technology decision gate (OQ-01) addressed before dashboard Bolts start
