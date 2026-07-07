# Units and Bolts Plan — Token Usage

**Skill:** ai-dlc-units  
**Created:** 2026-07-07  
**Status:** APPROVED — IN EXECUTION  
**Approved:** 2026-07-07

---

## Intent

Compose Units and Bolts from approved Inception artifacts for the Token Usage project.

---

## Scope

This plan covers the AI-DLC Units composition and Bolts definition:
- Mapping user stories, NFRs, risks, and assumptions
- Composing Units using cohesion, coupling, and independent-build criteria
- Defining Bolts as incremental build-validation steps
- Documenting dependencies and parallel/sequential assumptions

---

## Checkboxes

- [x] **Step 1 — Plan created and approved**
  Review approved Inception artifacts; identify unresolved open questions; request explicit human approval before executing any grouping work.

- [x] **Step 2 — Map stories, NFRs, risks, and assumptions**
  Produce a mapping table showing which stories, NFRs, risks, and assumptions logically cluster together before composing Units.

- [x] **Step 3 — Compose Units**
  Group stories into Units using cohesion, coupling, business capability, and independent-build criteria.
  Document in `docs/01-inception/05-units/units_composition.md`.

- [x] **Step 4 — Define Bolts**
  Define Bolts as incremental build-validation steps measured in hours/days, not weeks.
  Mark parallel vs sequential; document in `docs/01-inception/06-bolts/bolts_plan.md`.

- [x] **Step 5 — Exit criteria and approval**
  Confirm all Must stories assigned, Unit boundaries clear, dependencies documented, Bolts sized appropriately, and request human approval before moving to Domain Design.

  **Exit criteria check (completed 2026-07-07):**

  - [x] All Must stories assigned to Units — ✓ US-01, 02, 04, 05, 06
  - [x] All Should stories assigned to Units — ✓ US-07, 08, 09
  - [x] Unit boundaries reviewed — ✓ 3 Units with clear capabilities and documented boundary validation
  - [x] Dependencies documented — ✓ U-03→U-01→U-02 dependency chain
  - [x] Bolts sized for hours/days — ✓ All 9 Bolts 1-4h each
  - [x] Parallel/sequential assumptions documented — ✓ 5-wave execution map
  - [x] Human approval recorded — APPROVED 2026-07-07

- [x] **Step 6 — PROJECT_STATUS.md update**
  Record phase advancement and decisions.

- [x] **Step 7 — Session log and commit**
  Write session log; commit all Units/Bolts artifacts.

---

## Proposed Unit Composition Strategy (for approval)

Based on the approved user stories, I propose **3 Units** organized by technical layer and capability:

### Unit 1: **Token Capture Infrastructure**
**Business capability:** Capture and persist token usage records from OpenAI/Anthropic SDK calls.

**Rationale:** This is the data ingestion foundation. It has minimal dependencies and can be built independently. Loose coupling: provides a DB schema and write interface consumed by Unit 2.

**Stories:**
- US-01 (Record token usage via real-time hook)
- US-02 (Store usage records in SQLite)
- US-06 (Handle malformed records gracefully)
- US-07 (Label usage records with a workflow name)

**NFRs:** NFR-PERF-03, NFR-REL-01, NFR-REL-02, NFR-OPS-01, NFR-OPS-02, NFR-SEC-01, NFR-PRIV-01, NFR-MAINT-01

**Risks:** R-01, R-02, R-04, R-08, R-09

---

### Unit 2: **Dashboard Visualisation**
**Business capability:** Visualise token usage via web UI with Marimekko chart and date-range filtering.

**Rationale:** This is the presentation layer. Depends on Unit 1 (reads SQLite DB), but can be built once the schema contract is defined. Loose coupling: queries the DB via a stable schema interface.

**Stories:**
- US-04 (View usage dashboard with Marimekko chart)
- US-05 (Filter dashboard by date range)
- US-08 (View aggregated usage by model)
- US-09 (View aggregated usage by workflow)

**NFRs:** NFR-PERF-01, NFR-PERF-02, NFR-USE-02, NFR-SCAL-01

**Risks:** R-03, R-07, R-10, R-11

---

### Unit 3: **Provider Adapters**
**Business capability:** Isolate OpenAI and Anthropic SDK integration logic behind a common adapter interface.

**Rationale:** This is a cross-cutting technical enabler. It's small and foundational—needed by Unit 1 before the hook can capture usage. Can be built in parallel with Unit 1's core storage logic if the adapter interface is defined first. Loose coupling: provides a stable adapter interface consumed by Unit 1's hook.

**Stories:**
- US-01 (partial — provider-specific parsing logic)

**NFRs:** NFR-MAINT-01

**Risks:** R-02, R-06

---

## Dependency Classification

| From Unit | To Unit | Type | Reason |
|-----------|---------|------|--------|
| Unit 1 | Unit 3 | Sequential | Unit 1's hook needs the adapter interface to capture provider-specific usage data |
| Unit 2 | Unit 1 | Integration | Unit 2 queries the DB schema produced by Unit 1 |

---

## Proposed Bolt Sequence (for approval)

Each Bolt is an incremental build-validation cycle measured in hours or days.

### **Bolt 1: Provider Adapter Skeleton** (Unit 3)
- **Goal:** Define and implement the adapter interface + OpenAI adapter stub.
- **Output:** `src/adapters/base.py`, `src/adapters/openai_adapter.py` with a passing unit test.
- **Duration:** 1-2 hours.
- **Dependencies:** None.
- **Parallel status:** Can run in parallel with Bolt 2 if Bolt 2 is infrastructure-only (DB schema, no hook yet).

---

### **Bolt 2: SQLite Storage Layer** (Unit 1)
- **Goal:** Implement DB schema creation, record write, and configurable path (NFR-OPS-01).
- **Stories:** US-02 (partial).
- **Output:** `src/storage.py` with passing unit tests for schema creation and write.
- **Duration:** 2-3 hours.
- **Dependencies:** None (no adapter needed yet).
- **Parallel status:** Can run in parallel with Bolt 1.

---

### **Bolt 3: Real-Time Hook with Malformed Handling** (Unit 1)
- **Goal:** Implement the hook wrapper that calls the adapter, writes to storage, and handles malformed records (US-06).
- **Stories:** US-01, US-06, US-07 (partial — workflow label support).
- **Output:** `src/hook.py` with passing unit and integration tests.
- **Duration:** 3-4 hours.
- **Dependencies:** Bolt 1 (adapter interface), Bolt 2 (storage layer).
- **Parallel status:** Sequential after Bolts 1 and 2.

---

### **Bolt 4: Anthropic Adapter** (Unit 3)
- **Goal:** Implement the Anthropic adapter following the interface from Bolt 1.
- **Output:** `src/adapters/anthropic_adapter.py` with passing unit tests.
- **Duration:** 1-2 hours.
- **Dependencies:** Bolt 1 (interface defined).
- **Parallel status:** Can run in parallel with Bolt 3 or sequentially after.

---

### **Bolt 5: Technology Decision Gate — Web Framework + Chart Library** (Unit 2)
- **Goal:** Resolve OQ-01. Evaluate options (Flask+Plotly, Streamlit, other), document trade-offs in an ADR, and obtain human approval.
- **Stories:** Addresses R-11.
- **Output:** `docs/02-construction/01-architecture/technology_decisions.md` (or ADR).
- **Duration:** 1-2 hours (research + human decision).
- **Dependencies:** None.
- **Parallel status:** Can run in parallel with Bolts 1-4.

---

### **Bolt 6: Dashboard Data Layer** (Unit 2)
- **Goal:** Implement query logic for aggregation by model, workflow, and date range (NFR-PERF-01).
- **Stories:** US-08, US-09, US-05 (partial — query side only).
- **Output:** `src/queries.py` with passing unit tests and benchmark showing NFR-PERF-01 compliance.
- **Duration:** 2-3 hours.
- **Dependencies:** Bolt 2 (DB schema); Bolt 5 (framework choice if query logic is framework-specific).
- **Parallel status:** Sequential after Bolt 2; can overlap with Bolt 5 if query logic is framework-agnostic.

---

### **Bolt 7: Marimekko Chart Component** (Unit 2)
- **Goal:** Implement the Marimekko chart visualisation using the library chosen in Bolt 5.
- **Stories:** US-04 (partial — chart render only, no date picker yet).
- **Output:** Chart module with a sample HTML page or component test.
- **Duration:** 3-4 hours.
- **Dependencies:** Bolt 5 (library choice).
- **Parallel status:** Sequential after Bolt 5; can overlap with Bolt 6.

---

### **Bolt 8: Dashboard Web Server + Date Filter** (Unit 2)
- **Goal:** Implement the web server entry point, date-range picker, and wire chart + query layers together (NFR-USE-02).
- **Stories:** US-04, US-05.
- **Output:** `src/dashboard.py` or equivalent with a passing browser smoke test showing the full flow.
- **Duration:** 3-4 hours.
- **Dependencies:** Bolt 6 (data layer), Bolt 7 (chart component).
- **Parallel status:** Sequential after Bolts 6 and 7.

---

### **Bolt 9: End-to-End Validation + NFR Verification** (All Units)
- **Goal:** Run full integration tests and NFR benchmarks (NFR-PERF-01, 02, 03; NFR-REL-01, 02).
- **Stories:** All.
- **Output:** Passing E2E test suite, benchmark report showing NFR compliance, and a test results summary.
- **Duration:** 2-3 hours.
- **Dependencies:** All prior Bolts.
- **Parallel status:** Sequential — final validation.

---

## Parallel Execution Strategy

| Bolt Set | Parallelization |
|----------|----------------|
| Bolts 1, 2, 5 | Fully parallel — no shared dependencies |
| Bolt 3 | Sequential after 1 and 2 |
| Bolt 4 | Parallel with 3 or sequential after 1 |
| Bolt 6 | Sequential after 2 and 5 |
| Bolt 7 | Sequential after 5; can overlap with 6 |
| Bolt 8 | Sequential after 6 and 7 |
| Bolt 9 | Sequential after all |

**Estimated critical path:** Bolts 1 → 3 → 6 → 8 → 9 (~14-18 hours of focused work).

---

## Open Questions Review

| ID | Question | Status for Units/Bolts |
|----|----------|----------------------|
| OQ-01 | Web framework + chart library | Addressed by Bolt 5 (technology decision gate) |
| OQ-04 | Workflow label convention | Covered by US-07 in Unit 1 |
| OQ-05 | Marimekko chart metric (total vs prompt/completion) | Assumption recorded; total tokens primary; drill-down deferred to Phase 2 |

---

## Approval Request

**Please review the proposed composition:**

1. **3 Units:** Token Capture Infrastructure, Dashboard Visualisation, Provider Adapters — do these boundaries make sense?
2. **9 Bolts:** Each sized for hours/days — are the increments appropriate?
3. **Dependency classification and parallel strategy:** Any concerns or adjustments needed?

Reply with:
- Approval (e.g., "approved" or "proceed") — I will execute step by step.
- Any corrections to Unit boundaries, Bolt sizing, or parallel assumptions.

Do not proceed until explicit approval is received.
