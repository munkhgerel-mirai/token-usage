# Units Composition — Token Usage

**Skill:** ai-dlc-units  
**Created:** 2026-07-07  
**Status:** COMPLETE  
**Linked intent:** `docs/01-inception/01-intent-clarification/intent_clarification.md`  
**Mapping:** `docs/01-inception/99-plans/units_mapping.md`

---

## Summary

| Unit ID | Name | Stories | Status |
|---------|------|---------|--------|
| U-01 | Token Capture Infrastructure | US-01, US-02, US-06, US-07 | Active |
| U-02 | Dashboard Visualisation | US-04, US-05, US-08, US-09 | Active |
| U-03 | Provider Adapters | US-01 (adapter logic) | Active |

**All Must stories assigned:** US-01 ✓, US-02 ✓, US-04 ✓, US-05 ✓, US-06 ✓  
**All Should stories assigned:** US-07 ✓, US-08 ✓, US-09 ✓

---

## U-01 — Token Capture Infrastructure

### Business Capability / Outcome

Capture token usage from OpenAI and Anthropic SDK calls at call time, validate records, attach workflow labels, and persist them durably to a local SQLite database. This Unit is the data foundation for all downstream reporting and visualisation.

### Linked Stories

| Story ID | Title | Priority |
|----------|-------|----------|
| US-01 | Record token usage via real-time hook | Must |
| US-02 | Store usage records in SQLite | Must |
| US-06 | Handle malformed records gracefully | Must |
| US-07 | Label usage records with a workflow name | Should |

### Related NFRs

| NFR ID | Requirement |
|--------|-------------|
| NFR-PERF-03 | Hook overhead ≤ 50 ms per API call |
| NFR-REL-01 | Hook never crashes the caller's process |
| NFR-REL-02 | SQLite writes are atomic per record |
| NFR-OPS-01 | DB path configurable via env var or config file |
| NFR-OPS-02 | Actionable error messages for all common failure modes |
| NFR-SEC-01 | No secrets written to DB or logs |
| NFR-PRIV-01 | Usage records contain no PII |
| NFR-MAINT-01 | Hook uses provider adapter interface (not direct SDK calls) |
| NFR-SCAL-01 | SQLite schema supports up to 1 M records without redesign |
| NFR-COST-01 | No paid runtime dependencies |

### Related Risks

| Risk ID | Title | Mitigation owner |
|---------|-------|-----------------|
| R-01 | SQLite write contention under high call volume | Bolt 2 (WAL mode + async write queue) |
| R-04 | Hook overhead exceeds NFR-PERF-03 target | Bolt 3 (benchmark) |
| R-08 | SQLite file readable by other local processes | Bolt 2 (default path in user-owned dir) |
| R-09 | Prompt/completion content in error logs | Bolt 3 (code review gate) |
| R-12 | Placeholder filenames not cleaned up | First task of construction plan |

### Key Assumptions

| ID | Assumption |
|----|------------|
| A-01 | Workflow label is caller-supplied string; defaults to `"default"` |
| A-04 | Token usage data contains no PII |
| A-05 | SQLite DB path is configurable |
| A-06 | Thousands of records/day; single-user local SQLite is sufficient |
| A-07 | Hook is opt-in; no automatic SDK monkey-patching |

### Dependencies and Integration Points

| Dependency | Type | Direction | Description |
|------------|------|-----------|-------------|
| U-03 Provider Adapters | Sequential | U-03 → U-01 | U-01's hook uses the adapter interface to extract usage data from provider responses |
| SQLite schema contract | Integration | U-01 → U-02 | U-01 defines the DB schema; U-02 consumes it via read queries |

### Open Questions

| ID | Question | Resolution |
|----|----------|------------|
| OQ-04 | What constitutes a "workflow"? | Resolved: caller-supplied label, defaults to `"default"` (A-01) |

---

## U-02 — Dashboard Visualisation

### Business Capability / Outcome

Provide individual developers and team leads with a local web UI dashboard showing token usage by model and workflow as a Marimekko chart, filterable by date range. This Unit transforms stored usage data into actionable cost visibility.

### Linked Stories

| Story ID | Title | Priority |
|----------|-------|----------|
| US-04 | View usage dashboard with Marimekko chart | Must |
| US-05 | Filter dashboard by date range | Must |
| US-08 | View aggregated usage by model | Should |
| US-09 | View aggregated usage by workflow | Should |

### Related NFRs

| NFR ID | Requirement |
|--------|-------------|
| NFR-PERF-01 | Dashboard data query ≤ 2 s for up to 100 k records |
| NFR-PERF-02 | Dashboard page load ≤ 3 s for up to 100 k records |
| NFR-USE-02 | Dashboard launches with a single command within 5 s |
| NFR-SCAL-01 | Queries remain within performance targets at 1 M records |
| NFR-OPS-02 | Dashboard shows actionable error messages |
| NFR-COST-01 | No paid runtime dependencies |

### Related Risks

| Risk ID | Title | Mitigation owner |
|---------|-------|-----------------|
| R-03 | Marimekko chart library immaturity | Bolt 5 (technology decision gate) |
| R-07 | Dashboard UX readability with many segments | Bolt 7 (UX review + "other" bucket) |
| R-10 | SQLite database grows unbounded | Bolt 6 (timestamp index) |
| R-11 | Web framework tech decision delayed | Bolt 5 (resolved before Bolt 6/7 start) |

### Key Assumptions

| ID | Assumption |
|----|------------|
| A-02 | Dashboard served locally; not deployed to cloud |
| A-03 | Lightweight web/chart library; no paid dependencies |
| OQ-01 | Web framework TBD at technology decision gate (Bolt 5) |
| OQ-05 | Total tokens is the primary chart metric; prompt/completion drill-down deferred |

### Dependencies and Integration Points

| Dependency | Type | Direction | Description |
|------------|------|-----------|-------------|
| U-01 SQLite schema | Integration | U-01 → U-02 | U-02 reads token usage records via the schema defined by U-01 |
| Technology decision (Bolt 5) | External/system | Bolt 5 → U-02 | Web framework and chart library must be decided before Bolts 6, 7, 8 can be implemented |

### Open Questions

| ID | Question | Resolution |
|----|----------|------------|
| OQ-01 | Which web framework and chart library? | Deferred to Bolt 5 (technology decision gate) |
| OQ-05 | Total vs prompt/completion tokens in chart? | Assumption: total tokens primary; drill-down deferred to Phase 2 |

---

## U-03 — Provider Adapters

### Business Capability / Outcome

Isolate OpenAI and Anthropic SDK integration logic behind a common adapter interface so that the hook in U-01 is decoupled from provider-specific response structures. Enables adding future providers without modifying core logic.

### Linked Stories

| Story ID | Title | Notes |
|----------|-------|-------|
| US-01 | Record token usage via real-time hook | Adapter logic (provider-specific parsing) extracted into this Unit |

### Related NFRs

| NFR ID | Requirement |
|--------|-------------|
| NFR-MAINT-01 | Adding a third provider requires only a new adapter module; core hook unchanged |
| NFR-COST-01 | No paid runtime dependencies |

### Related Risks

| Risk ID | Title | Mitigation owner |
|---------|-------|-----------------|
| R-02 | Provider SDK breaking changes | Bolt 1+4 (adapter isolation + pinned deps) |
| R-06 | Scope expansion — new providers mid-construction | Adapter interface makes this safe; scope still gated by plan approval |

### Key Assumptions

| ID | Assumption |
|----|------------|
| A-03 | No paid dependencies; adapter uses the official OpenAI/Anthropic Python SDKs |
| A-07 | Hook calls adapters; adapters do not call the SDK directly on behalf of the caller |

### Dependencies and Integration Points

| Dependency | Type | Direction | Description |
|------------|------|-----------|-------------|
| U-01 hook | Sequential | U-03 → U-01 | U-01's hook imports and calls the adapter interface; adapter interface must be defined first |

### Open Questions

None — adapter interface design is straightforward given NFR-MAINT-01.

---

## Unit Boundary Validation

| Check | Result |
|-------|--------|
| No story is orphaned | ✓ All 8 active stories assigned |
| No story in multiple Units without explanation | ✓ US-01 appears in U-01 and U-03 — documented: U-03 owns the provider-specific parsing logic; U-01 owns the hook orchestration. The split is explicit. |
| Each Unit has a clear capability | ✓ U-01: ingest/persist; U-02: visualise; U-03: provider isolation |
| Dependencies are explicit | ✓ Three dependency relationships documented |
| Parallelization assumptions are documented | ✓ See Bolts plan |
| NFR and risk impacts are considered | ✓ All NFRs and risks assigned to at least one Unit |

---

## Dependency Summary

```
U-03 (Provider Adapters)
  ↓  [Sequential — adapter interface]
U-01 (Token Capture Infrastructure)
  ↓  [Integration — DB schema contract]
U-02 (Dashboard Visualisation)
```

**Critical path:** U-03 adapter interface → U-01 hook + storage → U-02 dashboard.  
**Parallelizable:** U-01 storage layer (Bolt 2) and U-03 adapter skeleton (Bolt 1) can build in parallel; U-02 data layer (Bolt 6) can start once U-01 schema is stable.
