# Test Results — B-01, B-02, B-03, B-04

**Project:** Token Usage  
**Date:** 2026-07-07  
**Related Code Generation Report:** `docs/02-construction/04-code-generation/code_generation_report.md`

## Approval Status

**Approved** — B-01, B-02, B-03, and B-04 checks are passing. Ready for B-06/B-07/B-08 (dashboard).

---

## Verification Summary

| Check | Command / Method | Result | Notes |
|-------|------------------|--------|-------|
| Unit tests (adapters) | `pytest tests/test_adapters.py` | Pass (17/17) | Interface, OpenAI adapter, Anthropic adapter, error handling |
| Unit/integration tests (hook) | `pytest tests/test_hook.py` | Pass (14/14) | Decorator, direct-response, context-manager scoped wrapping, OpenAI/Anthropic integration, storage failure isolation, malformed logging, workflow labels |
| B-04 targeted suite | `python -m pytest tests/test_adapters.py tests/test_hook.py` | Pass (31/31) | Adapter + hook integration coverage |
| Unit/integration tests (storage) | `pytest tests/test_storage.py` | Pass (11/11) | Schema, WAL, indexes, CRUD, aggregation |
| Template sync policy tests | `pytest tests/test_template_sync_policy.py` | Pass (12/12) | Template ownership and update preflight policy |
| Token usage core tests | `pytest tests/test_token_usage_core.py` | Pass (6/6) | CSV parsing, summarization, CLI compatibility |
| Full test suite | `python -m pytest tests` | **Pass (60/60)** | Full regression suite |
| Compile check | `python -m compileall src tests` | Pass | No syntax errors |
| Whitespace check | `git diff --check` | Pass | No trailing whitespace |
| DB integrity | `PRAGMA integrity_check` | Pass | Covered by storage tests after 100 writes |
| WAL mode | `PRAGMA journal_mode` | WAL | Covered by storage schema tests |
| Hook overhead | `test_hook_overhead_p95_under_50ms` | Pass | 1,000 hook writes; p95 ≤ 50 ms target |

---

## Failed Checks

None. All checks passed.

---

## Coverage Notes

| Area | Coverage / Evidence | Gaps |
|------|---------------------|------|
| Acceptance criteria | US-01 OpenAI and Anthropic hook write/skip warning paths, US-02 SQLite persistence, US-06 hook-side malformed handling, US-07 workflow labels | Dashboard handling for anomalous DB records in US-06 AC2 |
| Domain invariants | `TokenUsageRecord.__post_init__`, OpenAI/Anthropic adapter field validation, hook no-propagation for adapter/storage errors | Dashboard-side malformed row flagging |
| Integration points | OpenAI/Anthropic Adapter → Hook → Storage; SQLite aggregation queries | Dashboard query/chart/server integration |
| NFR / risk scenarios | NFR-REL-01, NFR-REL-02, NFR-OPS-01, NFR-OPS-02, NFR-SCAL-01, NFR-PERF-03, R-04, R-09, R-12 | NFR-PERF-01/02 dashboard benchmarks remain for B-06/B-07/B-08/B-09 |

---

## Follow-Ups

- **B-06/B-07/B-08:** Implement dashboard data query layer, Marimekko chart, and FastAPI server/date filter.
- **B-09:** Run final end-to-end validation, dashboard benchmarks, and security/privacy review across the full workflow.
