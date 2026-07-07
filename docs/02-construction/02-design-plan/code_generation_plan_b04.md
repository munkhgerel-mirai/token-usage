# Code Generation Plan - B-04 Anthropic Adapter

**Date:** 2026-07-07
**Skill:** ai-dlc-code-generation
**Bolt:** B-04 - Anthropic Adapter
**Status:** APPROVED - IN EXECUTION
**Approved:** 2026-07-07

---

## Context

This plan implements **B-04** (U-03 Provider Adapters) - the Anthropic adapter that follows the B-01 `TokenUsageAdapter` contract and lets the B-03 hook capture Anthropic token usage through the same adapter boundary used for OpenAI.

**Approved inputs:**
- Units: `docs/01-inception/05-units/units_composition.md` (U-03)
- Bolts: `docs/01-inception/06-bolts/bolts_plan.md` (B-04)
- User stories: US-01 (Anthropic provider-specific parsing logic), US-08 (model names reported without normalisation)
- NFRs: NFR-MAINT-01, NFR-REL-01, NFR-SEC-01, NFR-PRIV-01
- Risks: R-02, R-06, R-09
- Adapter contract: `src/adapters/base.py`
- Existing implementation pattern: `src/adapters/openai_adapter.py`, `tests/test_adapters.py`
- Hook integration point: `src/hook.py`

---

## Traceability

| Task | Bolt | Unit | Stories | NFRs | Risks |
|------|------|------|---------|------|-------|
| Implement Anthropic adapter | B-04 | U-03 | US-01 | NFR-MAINT-01, NFR-REL-01 | R-02, R-06 |
| Export adapter from package | B-04 | U-03 | US-01 | NFR-MAINT-01 | R-02 |
| Adapter unit tests | B-04 | U-03 | US-01, US-08 | NFR-MAINT-01, NFR-REL-01 | R-02 |
| Hook integration test with Anthropic adapter | B-04 | U-01/U-03 | US-01, US-07 | NFR-REL-01, NFR-SEC-01, NFR-PRIV-01 | R-02, R-09 |

---

## Checkboxes

- [x] **Step 1 - Plan approval**
  Request explicit human approval before implementation.

- [x] **Step 2 - Implement Anthropic adapter**
  - Create `src/adapters/anthropic_adapter.py` with `AnthropicAdapter(TokenUsageAdapter)`.
  - Set `provider_name` to `"anthropic"`.
  - Extract model from `response.model` or `response["model"]`.
  - Extract Anthropic token usage from object-like or dict-like `usage` values:
    - `input_tokens` -> `prompt_tokens`
    - `output_tokens` -> `completion_tokens`
    - `total_tokens` -> computed as input + output tokens
  - Return the common record shape expected by storage/hook:
    - provider, model, workflow, prompt_tokens, completion_tokens, total_tokens
  - Raise `AdapterError` for missing model, missing usage, missing token fields, malformed usage shape, or non-integer token values.
  - Keep error messages metadata-only; do not include raw response bodies, prompts, completions, or secrets.

- [x] **Step 3 - Export adapter**
  - Update `src/adapters/__init__.py` to export `AnthropicAdapter`.
  - Keep the existing OpenAI adapter API unchanged.

- [x] **Step 4 - Write tests**
  - Extend `tests/test_adapters.py` with Anthropic unit tests:
    - successful extraction from dict-like response
    - successful extraction from object-like response
    - default `"default"` workflow
    - missing `usage` raises `AdapterError`
    - missing `model` raises `AdapterError`
    - missing `input_tokens` or `output_tokens` raises `AdapterError`
    - non-integer token values raise `AdapterError`
    - adapter error messages do not include raw prompt/completion content
  - Extend `tests/test_hook.py` with an Anthropic adapter integration test:
    - `TokenUsageHook(adapter=AnthropicAdapter(), workflow="...")` writes an Anthropic record to SQLite.

- [x] **Step 5 - Run verification**
  - `python -m pytest tests/test_adapters.py tests/test_hook.py`
  - `python -m pytest tests`
  - `python -m compileall src tests`
  - `git diff --check`
  - Record results in `docs/02-construction/04-code-generation/test_results.md`.

- [x] **Step 6 - Update lifecycle artifacts and commit**
  - Update `docs/02-construction/04-code-generation/code_generation_report.md`.
  - Update `docs/02-construction/04-code-generation/test_results.md`.
  - Update `PROJECT_STATUS.md`.
  - Write a session log in `session-logs/`.
  - Commit the B-04 implementation with a Lore-protocol commit message.

---

## Design Assumptions

| ID | Assumption | Rationale |
|----|------------|-----------|
| AA-01 | No `anthropic` package dependency is added in B-04 | The adapter can be implemented and tested against dict/object response shapes; adding SDK dependencies is unnecessary for parsing logic and would require extra approval |
| AA-02 | Anthropic usage fields are `input_tokens` and `output_tokens` | Matches the expected Anthropic Messages API usage vocabulary and maps cleanly to the existing storage schema |
| AA-03 | `total_tokens` is computed by the adapter | Keeps storage and dashboard query logic provider-neutral |
| AA-04 | Model names are stored exactly as reported by Anthropic | US-08 requires model names from providers to be presented without normalisation |
| AA-05 | Adapter errors must not include raw responses | Mitigates R-09 and keeps logs free of prompt/completion content |

---

## Out of Scope

- Installing or pinning the Anthropic SDK package.
- Live network calls to Anthropic.
- Adding providers other than Anthropic.
- Dashboard query/chart/server work (B-06/B-07/B-08).

---

## Approval Request

Please review:

1. Scope: B-04 Anthropic adapter only; no new dependencies and no live provider calls.
2. Integration: Uses the existing `TokenUsageAdapter` contract and `TokenUsageHook(adapter=...)` path.
3. Traceability: US-01, US-08; NFR-MAINT-01, NFR-REL-01, NFR-SEC-01, NFR-PRIV-01; R-02, R-06, R-09.
4. Tests: Anthropic adapter unit tests plus one hook-to-SQLite integration test.

Reply with approval (for example, "approved" or "proceed") and I will execute the checkboxes step by step. Do not proceed until explicit approval is received.

---

## Execution Notes

- 2026-07-07 - Step 1 complete: human approved the B-04 plan with "approved".
- 2026-07-07 - Step 2 complete: created `src/adapters/anthropic_adapter.py` with dict/object response parsing, token field validation, provider-neutral output fields, and metadata-only errors.
- 2026-07-07 - Step 3 complete: exported `AnthropicAdapter` from `src/adapters/__init__.py`.
- 2026-07-07 - Step 4 complete: added Anthropic adapter unit tests and Anthropic hook-to-SQLite integration test.
- 2026-07-07 - Step 5 complete: `python -m pytest tests/test_adapters.py tests/test_hook.py` passed (31/31), `python -m pytest tests` passed (60/60), `python -m compileall src tests` passed, and `git diff --check` passed.
- 2026-07-07 - Step 6 complete: updated lifecycle artifacts and session log `session-logs/20260707_1025_codex_b04-anthropic-adapter.md`.
