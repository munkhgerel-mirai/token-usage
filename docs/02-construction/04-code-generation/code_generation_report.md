# Code Generation Report — B-01, B-02, B-03

**Date:** 2026-07-07  
**Bolts:** B-01, B-02, B-03
**Plans:** `docs/02-construction/02-design-plan/code_generation_plan_b01_b02.md`, `docs/02-construction/02-design-plan/code_generation_plan_b03.md`

---

## Changed Files

| File | Action | Description |
|------|--------|-------------|
| `src/token_usage_core.py` | Renamed | From `src/placeholder_app.py` |
| `tests/test_token_usage_core.py` | Renamed | From `tests/test_placeholder.py`; imports updated to `src.token_usage_core` |
| `src/adapters/__init__.py` | Created | Package exports: `AdapterError`, `TokenUsageAdapter`, `OpenAIAdapter` |
| `src/adapters/base.py` | Created | Abstract adapter interface with `AdapterError` exception |
| `src/adapters/openai_adapter.py` | Created | OpenAI-specific adapter implementation |
| `src/storage.py` | Created | SQLite storage layer with WAL mode, configurable path, aggregation queries |
| `tests/test_adapters.py` | Created | 9 unit tests for adapter interface and OpenAI adapter |
| `tests/test_storage.py` | Created | 11 integration tests for storage layer |
| `src/hook.py` | Created | `TokenUsageHook` with decorator, direct-response, and context-manager scoped wrapping modes |
| `tests/test_hook.py` | Created | 13 unit/integration tests for hook success, malformed handling, storage failures, workflow labels, and NFR-PERF-03 |
| `.gitignore` | Updated | Ignores local `.token_usage/` runtime database output |

---

## Traceability Mapping

| Task | Bolt | Unit | Story | NFR | Risk |
|------|------|------|-------|-----|------|
| Placeholder rename | — | — | — | — | R-12 |
| Adapter interface | B-01 | U-03 | US-01 (adapter logic) | NFR-MAINT-01 | R-02, R-06 |
| OpenAI adapter | B-01 | U-03 | US-01 | NFR-MAINT-01 | R-02 |
| Storage schema | B-02 | U-01 | US-02 | NFR-REL-02, NFR-OPS-01 | R-01, R-08, R-10 |
| WAL mode | B-02 | U-01 | US-02 | NFR-REL-02 | R-01 |
| Timestamp index | B-02 | U-01 | US-02 | NFR-SCAL-01 | R-10 |
| Configurable DB path | B-02 | U-01 | US-02 | NFR-OPS-01 | — |
| Aggregation queries | B-02 | U-01 | US-08, US-09 | NFR-PERF-01 | — |
| Hook wrapper | B-03 | U-01 | US-01, US-07 | NFR-PERF-03, NFR-REL-01 | R-04, R-09 |
| Malformed response handling | B-03 | U-01 | US-06 | NFR-REL-01, NFR-OPS-02, NFR-SEC-01, NFR-PRIV-01 | R-09 |
| Storage failure isolation | B-03 | U-01 | US-01, US-06 | NFR-REL-01, NFR-OPS-02 | R-04 |
| Hook benchmark | B-03 | U-01 | US-01, US-02 | NFR-PERF-03 | R-04 |

---

## Assumptions

| ID | Assumption |
|----|------------|
| CA-01 | Test DB path configured via `TOKEN_USAGE_DB` env var during tests to avoid project root pollution |
| CA-02 | `total_tokens` stored redundantly (not computed from prompt+completion) for query performance |
| CA-03 | Timestamp stored as ISO 8601 string; SQLite date queries work with ISO 8601 format |
| CA-04 | Default workflow is `"default"` if not provided by caller |
| CA-05 | Storage layer is synchronous; async handling deferred to B-03 hook |
| HA-01 | Context-manager mode scopes wrapped calls (`with TokenUsageHook() as hook: hook(api_call)(...)`) rather than monkey-patching SDK clients |
| HA-02 | Direct-response mode (`hook(response)`) records already returned responses and returns the same object |
| HA-03 | Hook-internal adapter and storage errors are logged to stderr and never raised to the caller |

---

## Deviations from Design

| ID | Original Design | Actual Implementation | Reason |
|----|-----------------|----------------------|--------|
| D-01 | Adapter interface defines `.extract_usage(response: Any)` | Interface defines `.extract_usage(response: Any)` returning `dict[str, Any]` | Aligns with NFR-MAINT-01 for clear contract |
| D-02 | Storage schema columns: provider, model, workflow, tokens | Schema matches NFR-SCAL-01 requirements with timestamp, provider, model, workflow, prompt_tokens, completion_tokens, total_tokens | Matches US-01 AC1 |
| D-03 | B-03 expected context manager or decorator | Implemented decorator, direct-response mode, and context-manager scoped wrapper; no SDK monkey-patching | Keeps hook opt-in and avoids broad SDK coupling |

---

## Verification Summary

| Check | Result |
|-------|--------|
| `python -m pytest tests/test_hook.py` | 13 passed |
| `python -m pytest tests` | 51 passed |
| `python -m compileall src tests` | Passed |
| `git diff --check` | Passed |
| NFR-PERF-03 benchmark | Passed via `test_hook_overhead_p95_under_50ms` (1,000 hook writes, p95 ≤ 50 ms) |
| Database integrity (PRAGMA integrity_check) | Passed |
| WAL mode (PRAGMA journal_mode) | WAL |

---

## Notes

- **No new dependencies** added; all code uses Python standard library (`sqlite3`, `os`, `pathlib`, `abc`, `datetime`).
- Placeholder filenames (`src/placeholder_app.py`, `tests/test_placeholder.py`) renamed per R-12 mitigation.
- B-01/B-02/B-03 are complete. B-04 (Anthropic adapter) is the next provider-adapter Bolt.
- B-06, B-07, B-08 (dashboard) are unblocked by the approved B-05 FastAPI + Plotly ADRs.
