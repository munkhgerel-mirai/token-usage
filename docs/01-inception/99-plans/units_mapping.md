# Units Mapping — Token Usage

**Skill:** ai-dlc-units  
**Created:** 2026-07-07  
**Purpose:** Map user stories, NFRs, risks, and assumptions to identify logical clusters before composing Units.

---

## Story-NFR-Risk Mapping

| Story | Primary Capability | NFRs | Risks | Key Assumptions |
|-------|-------------------|------|-------|----------------|
| US-01 | Capture token usage (hook) | NFR-PERF-03, NFR-REL-01, NFR-MAINT-01, NFR-SEC-01, NFR-PRIV-01 | R-02, R-04, R-09 | A-07 (opt-in), OQ-04 (workflow label) |
| US-02 | Persist records (SQLite) | NFR-REL-02, NFR-OPS-01, NFR-OPS-02, NFR-SCAL-01 | R-01, R-08, R-10 | A-05 (configurable path), A-06 (SQLite sufficient) |
| US-04 | Visualise (Marimekko dashboard) | NFR-PERF-02, NFR-USE-02 | R-03, R-07, R-11 | OQ-01 (framework TBD), OQ-05 (total tokens) |
| US-05 | Filter (date range) | NFR-PERF-02 | R-07 | OQ-03 (dashboard only) |
| US-06 | Handle malformed records | NFR-REL-01, NFR-OPS-02 | R-09 | Q11 (log, skip, warn) |
| US-07 | Label with workflow | — | R-05 | A-01 (defaults to "default") |
| US-08 | Aggregate by model | NFR-PERF-01, NFR-PERF-02 | R-02 | Q5 (OpenAI, Anthropic) |
| US-09 | Aggregate by workflow | NFR-PERF-01, NFR-PERF-02 | R-05 | A-01 |

---

## Logical Clusters (Pre-Units)

### Cluster A: **Data Ingestion & Storage**
- **Stories:** US-01, US-02, US-06, US-07
- **Shared capability:** Capture, validate, and persist token usage records
- **NFRs:** NFR-PERF-03, NFR-REL-01, NFR-REL-02, NFR-OPS-01, NFR-OPS-02, NFR-SEC-01, NFR-PRIV-01, NFR-MAINT-01, NFR-SCAL-01
- **Risks:** R-01, R-02, R-04, R-08, R-09
- **Coupling:** Low — exposes DB schema as contract for downstream consumers
- **Parallelization:** Can be built independently once provider adapter interface is defined

---

### Cluster B: **Presentation Layer**
- **Stories:** US-04, US-05, US-08, US-09
- **Shared capability:** Query, aggregate, and visualise token usage in web UI
- **NFRs:** NFR-PERF-01, NFR-PERF-02, NFR-USE-02
- **Risks:** R-03, R-07, R-10, R-11
- **Coupling:** Depends on Cluster A (reads DB schema)
- **Parallelization:** Can start once DB schema contract is defined; full implementation sequential after Cluster A

---

### Cluster C: **Provider Integration (Cross-Cutting)**
- **Stories:** US-01 (adapter logic only)
- **Shared capability:** Isolate OpenAI/Anthropic SDK integration behind a common interface
- **NFRs:** NFR-MAINT-01
- **Risks:** R-02, R-06
- **Coupling:** Very low — provides a stable interface consumed by Cluster A's hook
- **Parallelization:** Can be built in parallel with Cluster A's storage layer; hook assembly depends on both

---

## NFR Coverage by Cluster

| NFR | Cluster A | Cluster B | Cluster C |
|-----|-----------|-----------|-----------|
| NFR-PERF-01 | — | ✓ (query layer) | — |
| NFR-PERF-02 | — | ✓ (dashboard render) | — |
| NFR-PERF-03 | ✓ (hook overhead) | — | — |
| NFR-REL-01 | ✓ (hook isolation) | — | — |
| NFR-REL-02 | ✓ (atomic writes) | — | — |
| NFR-USE-02 | — | ✓ (single-command launch) | — |
| NFR-SEC-01 | ✓ (no secrets in DB) | — | — |
| NFR-SCAL-01 | ✓ (1M record capacity) | ✓ (query perf at scale) | — |
| NFR-OPS-01 | ✓ (configurable path) | — | — |
| NFR-OPS-02 | ✓ (error messages) | ✓ (dashboard errors) | — |
| NFR-MAINT-01 | ✓ (hook uses adapter) | — | ✓ (adapter isolation) |
| NFR-PRIV-01 | ✓ (metadata only) | — | — |
| NFR-COST-01 | ✓ | ✓ | ✓ |

---

## Risk Coverage by Cluster

| Risk | Cluster A | Cluster B | Cluster C |
|------|-----------|-----------|-----------|
| R-01 (Write contention) | ✓ | — | — |
| R-02 (SDK breaking changes) | ✓ | — | ✓ |
| R-03 (Chart library immaturity) | — | ✓ | — |
| R-04 (Hook overhead) | ✓ | — | — |
| R-05 (Workflow label not adopted) | ✓ | ✓ | — |
| R-06 (Scope expansion — new providers) | — | — | ✓ |
| R-07 (Dashboard UX readability) | — | ✓ | — |
| R-08 (SQLite file readable by others) | ✓ | — | — |
| R-09 (Prompt content in logs) | ✓ | — | — |
| R-10 (DB unbounded growth) | ✓ | ✓ | — |
| R-11 (Tech decision delayed) | — | ✓ | — |
| R-12 (Placeholder filenames) | ✓ | — | — |

---

## Dependency Graph

```
Cluster C (Provider Adapters)
    ↓
Cluster A (Data Ingestion & Storage) ← [DB schema contract]
    ↓
Cluster B (Presentation Layer)
```

**Type:** Sequential dependency from C → A, integration dependency from A → B.

---

## Cluster-to-Unit Mapping Proposal

| Cluster | Proposed Unit Name | Rationale |
|---------|-------------------|-----------|
| Cluster A | **Unit 1: Token Capture Infrastructure** | High cohesion around data ingestion and persistence; clear boundary at DB schema |
| Cluster B | **Unit 2: Dashboard Visualisation** | High cohesion around presentation and aggregation; depends only on stable DB schema |
| Cluster C | **Unit 3: Provider Adapters** | Small, foundational, cross-cutting enabler; isolates provider-specific logic |

**All Must stories (US-01, 02, 04, 05, 06) are assigned.**  
**Should stories (US-07, 08, 09) are assigned.**
