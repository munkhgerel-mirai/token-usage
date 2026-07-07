# Non-Functional Requirements — Token Usage

**Skill:** ai-dlc-inception  
**Created:** 2026-07-07  
**Status:** COMPLETE  
**Linked intent:** `docs/01-inception/01-intent-clarification/intent_clarification.md`  
**NFR catalog:** `docs/00-methodology/01-skills/ai-dlc-inception/references/nfr_catalog.md`

---

## Summary

| ID | Category | Requirement | Priority |
|----|----------|-------------|----------|
| NFR-PERF-01 | Performance | Dashboard data query completes within 2 s for up to 100 k records | Must |
| NFR-PERF-02 | Performance | Dashboard page loads within 3 s for up to 100 k records | Must |
| NFR-PERF-03 | Performance | Hook overhead per API call ≤ 50 ms | Must |
| NFR-REL-01 | Reliability | Hook never crashes the caller's process | Must |
| NFR-REL-02 | Reliability | SQLite writes are atomic per record | Must |
| NFR-USE-01 | Usability | Not applicable — CLI removed from scope; see rationale | — |
| NFR-USE-02 | Usability | Dashboard accessible via a single command | Must |
| NFR-SEC-01 | Security | No API keys or secrets written to the database or logs | Must |
| NFR-SCAL-01 | Scalability | SQLite schema supports up to 1 M records without redesign | Should |
| NFR-COMP-01 | Compliance | Not applicable — see rationale | — |
| NFR-OPS-01 | Operability | DB path is user-configurable via environment variable or config file | Must |
| NFR-OPS-02 | Operability | Hook and dashboard emit actionable error messages for common failure modes | Must |
| NFR-MAINT-01 | Maintainability | Provider adapters are isolated behind a common interface | Should |
| NFR-PRIV-01 | Privacy | Usage records contain no PII | Must |
| NFR-COST-01 | Cost | No paid runtime dependencies required for Phase 1 | Must |

---

## Performance

### NFR-PERF-01 — Dashboard data query time

| Field | Value |
|-------|-------|
| Requirement | The data layer query backing the dashboard chart completes within an acceptable time at expected data volume |
| Target measure | 95th-percentile query time ≤ 2 s for a local SQLite database containing up to 100 000 records |
| Rationale | Dashboard chart render time (NFR-PERF-02) depends on query speed; thousands of records/day means ~100 k records in a few weeks |
| Verification method | Benchmark test with a seeded SQLite database of 100 k records; measure query wall-clock time |
| Linked stories | US-08, US-09 |

### NFR-PERF-02 — Dashboard page load time

| Field | Value |
|-------|-------|
| Requirement | The dashboard page renders the Marimekko chart within an acceptable time at expected data volume |
| Target measure | Page fully rendered ≤ 3 s (including chart render) for up to 100 000 records in the selected date range |
| Rationale | A slow dashboard discourages daily use; local server removes network latency as a variable |
| Verification method | Manual timing and/or automated browser test with a seeded database of 100 k records |
| Linked stories | US-04, US-05 |

### NFR-PERF-03 — Hook overhead per API call

| Field | Value |
|-------|-------|
| Requirement | The real-time hook adds minimal latency to each intercepted API call |
| Target measure | Hook processing time (DB write + any pre/post logic) ≤ 50 ms per call, measured independently of network latency to the AI provider |
| Rationale | Developers will abandon the hook if it noticeably slows their API calls |
| Verification method | Unit benchmark measuring hook execution time with a test SQLite DB; run 1 000 consecutive writes and take 95th percentile |
| Linked stories | US-01, US-02 |

---

## Reliability

### NFR-REL-01 — Hook process isolation

| Field | Value |
|-------|-------|
| Requirement | A failure inside the hook (DB error, unexpected exception) must never raise an unhandled exception into the caller's process |
| Target measure | Zero unhandled exceptions propagated to caller for any hook-internal error; all errors are caught, logged to stderr, and the API call result is returned normally |
| Rationale | Developers opt in to tracking; if tracking breaks their code they will remove it |
| Verification method | Unit tests injecting DB errors and unexpected exceptions; assert caller receives the normal API response |
| Linked stories | US-01, US-06 |

### NFR-REL-02 — Atomic SQLite writes

| Field | Value |
|-------|-------|
| Requirement | Each usage record write is atomic; a crash mid-write must not leave a partial record |
| Target measure | No partial records in the database after simulated write interruption |
| Rationale | Partial records would corrupt aggregation results and the audit trail |
| Verification method | Integration test simulating process kill during write; verify DB integrity with `PRAGMA integrity_check` |
| Linked stories | US-02 |

---

## Usability

### NFR-USE-01 — CLI help coverage

**Category status: Not applicable**

Rationale: CLI commands (summary, export) were removed from Phase 1 scope on 2026-07-07 per human decision. The sole user interface is the web UI dashboard. Dashboard usability is covered by NFR-USE-02.

Human validation: confirmed via scope change decision on 2026-07-07.

### NFR-USE-02 — Single-command dashboard launch

| Field | Value |
|-------|-------|
| Requirement | The dashboard requires only one command to start and open |
| Target measure | Running `token-usage dashboard` starts the local server and opens the default browser within 5 s on a cold start |
| Rationale | Reduces friction for daily use; a multi-step launch would discourage adoption |
| Verification method | Manual test on a clean environment; measure time from command invocation to browser open |
| Linked stories | US-04 |

---

## Security

### NFR-SEC-01 — No secrets in storage or logs

| Field | Value |
|-------|-------|
| Requirement | API keys, bearer tokens, and any other secrets must never be written to the SQLite database, log output, or error messages |
| Target measure | Secret scan of DB schema and all log/error output paths finds zero fields or format strings that could capture secrets |
| Rationale | The SQLite file is local and unencrypted; secrets written there would be exposed to anyone with file system access |
| Verification method | Code review of hook implementation; automated secret scan (e.g., `truffleHog` or `detect-secrets`) on the repository |
| Linked stories | US-01, US-02 |

---

## Scalability

### NFR-SCAL-01 — SQLite record capacity

| Field | Value |
|-------|-------|
| Requirement | The SQLite schema and query patterns must remain correct and performant up to 1 million records without schema migration |
| Target measure | All queries complete within NFR-PERF-01/02 targets at 1 M records; no schema changes required to reach that volume |
| Rationale | Thousands of records/day means 1 M records is reachable within a year of active use; designing for this now avoids a breaking migration |
| Verification method | Performance test with a seeded database of 1 M records against all query paths |
| Linked stories | US-02, US-04 |

---

## Compliance

**Category status: Not applicable for Phase 1**

Rationale: Token Usage is a local developer tool. It does not process regulated data, has no external audit obligations, and is not subject to a known regulatory framework (GDPR, HIPAA, SOC 2, etc.) for Phase 1. Usage records contain no PII (confirmed by human, Q18). This assessment must be revisited if the tool is extended to handle personal data or deployed in a regulated environment.

Human validation: confirmed via Q18 and Q19 answers on 2026-07-07.

---

## Operability

### NFR-OPS-01 — Configurable DB path

| Field | Value |
|-------|-------|
| Requirement | The SQLite database path must be configurable without code changes |
| Target measure | Path is read from an environment variable (`TOKEN_USAGE_DB`) or a config file; a sensible default is used if neither is set |
| Rationale | Developers may need to store the DB in a project-local or shared location; hardcoding the path would prevent reuse across projects |
| Verification method | Integration test setting the env var and confirming the DB is created at the specified path |
| Linked stories | US-02 |

### NFR-OPS-02 — Actionable error messages

| Field | Value |
|-------|-------|
| Requirement | All user-facing error conditions include a clear message stating what went wrong and how to resolve it |
| Target measure | The following failure modes each produce a distinct, actionable message: missing DB config, DB file not found, DB schema mismatch, malformed record, provider API error with no usage data |
| Rationale | Developers debugging a tool should not need to read stack traces to understand a common failure |
| Verification method | Unit and integration tests asserting error message content for each listed failure mode |
| Linked stories | US-02, US-06 |

---

## Maintainability

### NFR-MAINT-01 — Provider adapter isolation

| Field | Value |
|-------|-------|
| Requirement | OpenAI and Anthropic integration logic must be isolated behind a common provider adapter interface so that adding a new provider does not require changes to the core recording or storage logic |
| Target measure | Adding a third provider requires changes only within a new adapter module and its registration; core hook, storage, and dashboard code is unchanged |
| Rationale | OpenAI and Anthropic are Phase 1 providers; the design must not make adding a third provider a refactor of core logic |
| Verification method | Architecture review at design-plan phase; confirmed by adding a stub third-provider adapter without touching core modules |
| Linked stories | US-01 |

---

## Privacy

### NFR-PRIV-01 — No PII in usage records

| Field | Value |
|-------|-------|
| Requirement | Usage records must not contain the content of prompts, completions, or any personal data — only metadata (timestamp, provider, model, workflow, token counts) |
| Target measure | SQLite schema review and log/telemetry review confirm no prompt or completion text fields exist; no user-identifying fields are present |
| Rationale | Storing prompt/completion text would introduce privacy risk even though the current use case has no PII; keeping records to metadata-only is the safest default |
| Verification method | Schema review; code review of hook record construction confirming only metadata fields are written |
| Linked stories | US-01, US-02 |

---

## Cost

### NFR-COST-01 — No paid runtime dependencies

| Field | Value |
|-------|-------|
| Requirement | Phase 1 must be runnable using only free, open-source Python packages |
| Target measure | Zero paid or commercially licensed runtime dependencies; all dependencies installable via `pip` from PyPI at no cost |
| Rationale | The tool is a developer utility; adding cost to run it would undermine its value proposition |
| Verification method | Dependency review at technology decision gate; `pip install` on a clean environment succeeds with no paid license prompts |
| Linked stories | All |

---

## Traceability

**Intent:** All NFRs are grounded in the clarified intent (`docs/01-inception/01-intent-clarification/intent_clarification.md`) — specifically the constraints (Python, local web server, SQLite, thousands/day volume, no PII) and the Phase 1 success criterion (Marimekko dashboard only).

| NFR | Linked stories | Linked risks | Intent dimension |
|-----|---------------|--------------|-----------------|
| NFR-PERF-01 | US-08, US-09 | R-10 | Dashboard data query speed |
| NFR-PERF-02 | US-04, US-05 | R-03, R-07 | Dashboard responsiveness |
| NFR-PERF-03 | US-01, US-02 | R-01, R-04 | Hook non-intrusiveness |
| NFR-REL-01 | US-01, US-06 | R-02, R-04 | Hook stability |
| NFR-REL-02 | US-02 | R-01 | Audit trail integrity |
| NFR-USE-01 | — | — | Not applicable (CLI removed from scope) |
| NFR-USE-02 | US-04 | R-07, R-11 | Dashboard accessibility |
| NFR-SEC-01 | US-01, US-02 | R-08, R-09 | Secret safety |
| NFR-SCAL-01 | US-02, US-04 | R-10 | Long-term data growth |
| NFR-COMP-01 | — | — | Not applicable (no PII, no regulation) |
| NFR-OPS-01 | US-02 | R-10 | Configurable storage path |
| NFR-OPS-02 | US-02, US-06 | R-11 | Operational error clarity |
| NFR-MAINT-01 | US-01 | R-02, R-06 | Provider extensibility |
| NFR-PRIV-01 | US-01, US-02 | R-09 | Metadata-only records |
| NFR-COST-01 | All | R-11 | Free open-source runtime |
