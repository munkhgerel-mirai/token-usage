# Code Generation Plan — B-01, B-02, and Placeholder Cleanup

**Date:** 2026-07-07  
**Skill:** ai-dlc-code-generation  
**Bolts:** B-01 (Provider Adapter Skeleton + OpenAI), B-02 (SQLite Storage Layer)  
**Status:** APPROVED — IN EXECUTION  
**Approved:** 2026-07-07

---

## Context

This plan implements **B-01** (U-03 Provider Adapters) and **B-02** (U-01 Token Capture Infrastructure — storage layer only), and cleans up placeholder filenames flagged in R-12.

**Approved inputs:**
- Units: `docs/01-inception/05-units/units_composition.md` (U-01, U-03)
- Bolts: `docs/01-inception/06-bolts/bolts_plan.md` (B-01, B-02)
- User stories: US-01, US-02
- NFRs: NFR-REL-02, NFR-OPS-01, NFR-MAINT-01, NFR-SCAL-01
- Risks: R-01, R-02, R-08, R-10, R-12
- Technology decisions: No framework/dependency needed for B-01/B-02; Python standard library only + `sqlite3`

**Out of scope for this plan:**
- B-03 (hook) — sequential after B-01 + B-02
- B-04 (Anthropic adapter) — can run parallel with or after B-01
- B-06, B-07, B-08 (dashboard) — sequential after B-05 (complete)

---

## Technology Approval Check

| Technology | Approved ADR | Usage in this plan |
|------------|--------------|-------------------|
| Python | Implicit (project runtime) | ✓ |
| `sqlite3` (Python stdlib) | No ADR needed (stdlib) | ✓ B-02 storage layer |
| No new dependencies | NFR-COST-01 | ✓ |

---

## Traceability

| Task | Bolt | Unit | Stories | NFRs | Risks |
|------|------|------|---------|------|-------|
| Rename `src/placeholder_app.py` → `src/token_usage_core.py` | — | — | — | — | R-12 |
| Rename `tests/test_placeholder.py` → `tests/test_token_usage_core.py` | — | — | — | — | R-12 |
| Create `src/adapters/base.py` — abstract adapter interface | B-01 | U-03 | US-01 (adapter logic) | NFR-MAINT-01 | R-02, R-06 |
| Create `src/adapters/openai_adapter.py` — OpenAI adapter implementation | B-01 | U-03 | US-01 | NFR-MAINT-01 | R-02 |
| Create `tests/test_adapters.py` — unit tests for adapters | B-01 | U-03 | US-01 | NFR-MAINT-01 | R-02 |
| Create `src/storage.py` — SQLite storage with schema, WAL, configurable path, timestamp index | B-02 | U-01 | US-02 | NFR-REL-02, NFR-OPS-01, NFR-SCAL-01 | R-01, R-08, R-10 |
| Create `tests/test_storage.py` — unit and integration tests for storage | B-02 | U-01 | US-02 | NFR-REL-02, NFR-OPS-01 | R-01, R-10 |

---

## Checkboxes

- [x] **Step 1 — Plan approved**
  Request explicit human approval before implementation.

- [x] **Step 2 — Placeholder filename cleanup**
  Rename `src/placeholder_app.py` → `src/token_usage_core.py`;  
  Rename `tests/test_placeholder.py` → `tests/test_token_usage_core.py`;  
  Update imports in `tests/test_token_usage_core.py`.

- [ ] **Step 3 — B-01 implementation**
  - Create `src/adapters/__init__.py`
  - Create `src/adapters/base.py` with abstract `TokenUsageAdapter` interface
  - Create `src/adapters/openai_adapter.py` with `OpenAIAdapter` implementation
  - Create `tests/test_adapters.py` with unit tests covering:
    - OpenAI adapter extracts `prompt_tokens`, `completion_tokens`, `total_tokens`, `model` from mocked response
    - Adapter raises `AdapterError` on missing usage data
    - Interface contract is honored

- [ ] **Step 4 — B-02 implementation**
  - Create `src/storage.py` with:
    - DB initialization and schema creation (auto-create if missing)
    - WAL mode enabled (R-01 mitigation)
    - Configurable path via `TOKEN_USAGE_DB` env var (NFR-OPS-01)
    - Timestamp index created at schema init (R-10 mitigation)
    - Atomic record write (NFR-REL-02)
    - Schema: `timestamp TEXT, provider TEXT, model TEXT, workflow TEXT, prompt_tokens INTEGER, completion_tokens INTEGER, total_tokens INTEGER`
  - Create `tests/test_storage.py` with unit and integration tests covering:
    - Schema auto-creation
    - Configurable path via env var
    - WAL mode confirmed via `PRAGMA journal_mode`
    - Timestamp index exists
    - Atomic write verified
    - `PRAGMA integrity_check` passes after write
    - p95 write time benchmark ≤ 50 ms for 1,000 sequential writes (NFR-PERF-03 — deferred to B-03 but measured here for baseline)

- [x] **Step 5 — Run verification**
  - `python -m pytest tests/` — all tests pass
  - `python -m compileall src tests` — no syntax errors
  - `git diff --check` — no whitespace errors
  - Record results in `docs/02-construction/04-code-generation/test_results.md`

- [x] **Step 6 — Produce code generation report**
  - Write `docs/02-construction/04-code-generation/code_generation_report.md` with changed files, traceability, assumptions, deviations

- [x] **Step 7 — Update PROJECT_STATUS.md**
  - Mark B-01 and B-02 as Complete
  - Update Bolt status table

- [x] **Step 8 — Session log and commit**
  - Write session log
  - Commit all code, tests, and artifacts

---

## Design Assumptions

| ID | Assumption | Rationale |
|----|------------|-----------|
| DA-01 | Adapter interface defines `.extract_usage(response: Any) -> dict` returning `{provider, model, workflow, prompt_tokens, completion_tokens, total_tokens}` | Stable contract for B-03 hook to call |
| DA-02 | Adapter raises `AdapterError` on missing usage data (US-06 malformed handling deferred to B-03) | Interface contract for error signaling |
| DA-03 | Storage schema uses `TEXT` for timestamp (ISO 8601 format) | SQLite date queries work with ISO 8601 strings |
| DA-04 | `total_tokens` stored redundantly (not computed) | Matches US-01 AC1 (record contains total_tokens); avoids recomputation |
| DA-05 | No async I/O in B-02 storage layer | B-03 hook will handle async/queue if needed; storage layer is sync SQLite API |
| DA-06 | `workflow` defaults to `"default"` if not provided (A-01) | Deferred to B-03 hook; storage layer accepts any string |

---

## Approval Request

**Please review:**

1. Scope: B-01 (adapter interface + OpenAI), B-02 (SQLite storage), placeholder filename cleanup
2. Technology: Python stdlib only + `sqlite3` (no new dependencies)
3. Traceability: All tasks linked to Bolts, Units, Stories, NFRs, Risks
4. Checkboxes: 8 steps covering implementation, testing, verification, artifacts

Reply with:
- Approval (e.g., "approved" or "proceed") — I will execute step by step.
- Any corrections to scope, assumptions, or checkboxes.

Do not proceed until explicit approval is received.
