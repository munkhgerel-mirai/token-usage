# Code Generation Plan — B-03 Real-Time Hook

**Date:** 2026-07-07
**Skill:** ai-dlc-code-generation
**Bolt:** B-03 — Real-Time Hook + Malformed Record Handling
**Status:** APPROVED — IN EXECUTION
**Approved:** 2026-07-07

---

## Context

This plan implements **B-03** (U-01 Token Capture Infrastructure) — the real-time hook that intercepts API calls, uses adapters to extract usage, writes records to storage, and handles malformed records gracefully.

**Approved inputs:**
- Units: `docs/01-inception/05-units/units_composition.md` (U-01)
- Bolts: `docs/01-inception/06-bolts/bolts_plan.md` (B-03)
- User stories: US-01, US-06, US-07
- NFRs: NFR-PERF-03, NFR-REL-01, NFR-OPS-02
- Risks: R-04, R-09, R-12
- Adapters: `src/adapters/` (B-01 complete)
- Storage: `src/storage.py` (B-02 complete)

---

## Traceability

| Task | Bolt | Unit | Stories | NFRs | Risks |
|------|------|------|---------|------|-------|
| Implement hook wrapper | B-03 | U-01 | US-01, US-07 | NFR-PERF-03, NFR-REL-01 | R-04, R-09 |
| Malformed record handling | B-03 | U-01 | US-06 | NFR-REL-01, NFR-OPS-02 | R-09 |
| Unit tests | B-03 | U-01 | US-01, US-06, US-07 | NFR-REL-01 | R-04, R-09 |
| Integration tests | B-03 | U-01 | US-01, US-02 | NFR-REL-01 | R-04, R-09 |

---

## Checkboxes

- [x] **Step 1 — Plan approved**
  Request explicit human approval before implementation.

- [x] **Step 2 — Implement B-03 hook**
  - Create `src/hook.py` with:
    - `TokenUsageHook` class with `__call__`/`__enter__` and `__exit__` methods
    - Adapter selection (OpenAI or Anthropic)
    - Extract usage via adapter (default workflow if not provided)
    - Write to storage with error handling
    - No exception propagation to caller (R-01 mitigation)
  - Use `src/adapters.base.AdapterError` for adapter errors
  - Log warnings to stderr for malformed/skipped records (US-06)

- [x] **Step 3 — Write tests**
  - Create `tests/test_hook.py` with:
    - Unit tests: successful capture, missing adapter, malformed response, configuration error
    - Integration tests: end-to-end with storage write, verify record in DB
    - Test workflow label override and default `"default"`

- [x] **Step 4 — Run verification**
  - `python -m pytest tests/` — all tests pass
  - `python -m compileall src tests` — no syntax errors
  - `git diff --check` — no whitespace errors
  - Benchmark hook overhead ≤ 50 ms (NFR-PERF-03)
  - Record results in `docs/02-construction/04-code-generation/test_results.md`

- [x] **Step 5 — Update PROJECT_STATUS.md, write session log and commit**

---

## Design Assumptions

| ID | Assumption | Rationale |
|----|------------|-----------|
| HA-01 | Hook supports both context manager (`with hook:`) and direct call (`hook(response)`) patterns | Flexible API for different usage styles; context manager preferred for SDK wrapping |
| HA-02 | Workflow label defaults to `"default"` if not provided by caller | Defer responsibility to caller; storage accepts it (DA-06 from B-02) |
| HA-03 | Malformed response triggers `AdapterError`; hook logs warning and returns normal result | US-06 AC1 — log and skip without crashing caller (R-04 mitigation) |
| HA-04 | No async I/O in hook layer (storage is sync) | B-02 storage uses synchronous SQLite API; async handling deferred to future optimization |

---

## Approval Request

**Please review:**

1. Scope: B-03 Real-Time Hook with workflow label support, malformed handling
2. Integration: Uses `src/adapters/` (B-01), `src/storage.py` (B-02)
3. NFRs: NFR-PERF-03 (hook overhead ≤ 50 ms), NFR-REL-01 (no exception to caller)
4. Traceability: US-01, US-06, US-07; R-04, R-09 mitigated

Reply with:
- Approval (e.g., "approved" or "proceed") — I will execute step by step.
- Any corrections to scope, assumptions, or checkboxes.

Do not proceed until explicit approval is received.

---

## Execution Notes

- 2026-07-07 — Step 2 complete: implemented `src/hook.py` with decorator wrapping, direct-response capture, context-manager scoped wrapping, workflow label override, stderr warnings, and no propagation of hook-internal adapter/storage errors.
- 2026-07-07 — Step 3 complete: `tests/test_hook.py` uses a per-test `TOKEN_USAGE_DB` path and covers successful capture, malformed response handling, storage failure isolation, raw-response-safe warnings, workflow labels, and hook overhead.
- 2026-07-07 — Step 4 complete: `python -m pytest tests/test_hook.py` passed (13/13), `python -m pytest tests` passed (51/51), and `python -m compileall src tests` passed.
- 2026-07-07 — Step 5 complete: `PROJECT_STATUS.md`, `code_generation_report.md`, `test_results.md`, and this plan were updated; session log `session-logs/20260707_1013_codex_b03-hook-closure.md` created.
