# User Stories — Token Usage

**Skill:** ai-dlc-inception  
**Created:** 2026-07-07  
**Status:** COMPLETE  
**Linked intent:** `docs/01-inception/01-intent-clarification/intent_clarification.md`

---

## Summary

| ID | Priority | Title | Status |
|----|----------|-------|--------|
| US-01 | Must | Record token usage via real-time hook | Active |
| US-02 | Must | Store usage records in SQLite | Active |
| US-03 | ~~Must~~ | ~~View today's usage summary via CLI~~ | **Dropped** |
| US-04 | Must | View usage dashboard with Marimekko chart | Active |
| US-05 | Must | Filter dashboard by date range | Active |
| US-06 | Must | Handle malformed records gracefully | Active |
| US-07 | Should | Label usage records with a workflow name | Active |
| US-08 | Should | View aggregated usage by model | Active |
| US-09 | Should | View aggregated usage by workflow | Active |
| US-10 | ~~Nice~~ | ~~Export usage data to CSV~~ | **Dropped** |

**Scope change note (2026-07-07):** US-03 and US-10 dropped per human decision. Web UI dashboard is the sole reporting interface for Phase 1.

---

## US-01 — Record token usage via real-time hook

**Priority:** Must  
**Role:** Developer  
**Goal:** Wrap an OpenAI or Anthropic SDK call so that token usage is captured automatically at call time  
**Business value:** Provides the raw data needed for all cost visibility and audit trail features without requiring manual data entry

**Acceptance criteria:**

- Given a developer wraps an API call using the Token Usage hook,  
  When the API call completes successfully,  
  Then a usage record is written containing: timestamp, provider, model, workflow label, prompt tokens, completion tokens, and total tokens.

- Given a developer wraps an API call using the Token Usage hook,  
  When the API call fails or returns no usage data,  
  Then no record is written and a warning is logged to stderr.

- Given the hook is not configured (e.g., no DB path set),  
  When the developer attempts to make a tracked call,  
  Then the hook raises a clear configuration error before the API call is made.

**Dependencies/assumptions:** A-07 (hook is opt-in); OQ-04 (workflow is a caller-supplied label).

---

## US-02 — Store usage records in SQLite

**Priority:** Must  
**Role:** Developer  
**Goal:** Persist captured token usage records in a local SQLite database  
**Business value:** Enables historical querying, aggregation, and audit trail without external infrastructure

**Acceptance criteria:**

- Given a usage record is captured by the hook,  
  When the record is persisted,  
  Then it is written to the configured SQLite file with all required fields intact.

- Given the SQLite file does not yet exist,  
  When the first record is written,  
  Then the database and schema are created automatically.

- Given the SQLite file path is not configured,  
  When the hook attempts to persist a record,  
  Then a clear error is raised indicating the missing configuration.

- Given thousands of records are written in a single day,  
  When a query is run,  
  Then it completes within an acceptable time (see NFR-PERF-01).

**Dependencies/assumptions:** A-05 (DB path is configurable); A-06 (SQLite sufficient for thousands/day single-user load).

---

## ~~US-03 — View today's usage summary via CLI~~ (DROPPED)

**Status:** Dropped from Phase 1 scope on 2026-07-07 per human decision.  
**Reason:** Web UI dashboard is the sole reporting interface; CLI summary not required.

---

## US-04 — View usage dashboard with Marimekko chart

**Priority:** Must  
**Role:** Developer / Team lead  
**Goal:** Open a local web UI showing today's token usage as a Marimekko chart broken down by model and workflow  
**Business value:** Provides an at-a-glance proportional view of where tokens are being spent across models and workflows

**Acceptance criteria:**

- Given usage records exist,  
  When the developer runs `token-usage dashboard`,  
  Then a local web server starts and the default browser opens to the dashboard page.

- Given the dashboard is open,  
  When it loads,  
  Then a Marimekko chart is rendered showing each model as a column (width proportional to total tokens for that model) and each workflow as a segment within the column (height proportional to workflow share within the model).

- Given the dashboard is open,  
  When the user hovers over a chart segment,  
  Then a tooltip shows the model name, workflow name, prompt tokens, completion tokens, and total tokens.

- Given no usage records exist for the selected period,  
  When the dashboard loads,  
  Then an empty-state message is shown rather than a blank or broken chart.

**Dependencies/assumptions:** OQ-01 (web framework TBD at technology decision gate); OQ-02 (separate `dashboard` command); OQ-05 (total tokens as primary metric).

---

## US-05 — Filter dashboard by date range

**Priority:** Must  
**Role:** Developer / Team lead  
**Goal:** Select a date range in the dashboard to filter the Marimekko chart to only that period  
**Business value:** Enables trend analysis and cost review across arbitrary time windows

**Acceptance criteria:**

- Given the dashboard is open,  
  When the user selects a start date and end date using the date picker,  
  Then the Marimekko chart updates to show only records within that inclusive date range.

- Given a date range is selected,  
  When the range returns no records,  
  Then the chart shows an empty-state message.

- Given the dashboard is first loaded,  
  When no date range is selected,  
  Then the chart defaults to today's date.

**Dependencies/assumptions:** OQ-03 (date-range filtering applies to both CLI and dashboard).

---

## US-06 — Handle malformed records gracefully

**Priority:** Must  
**Role:** Developer  
**Goal:** Ensure that a bad or incomplete record does not crash the hook or corrupt the database  
**Business value:** Maintains system reliability and prevents data loss for valid records when edge cases occur

**Acceptance criteria:**

- Given the hook receives an API response with missing or null usage fields,  
  When it attempts to write the record,  
  Then the record is skipped, a warning is written to stderr with the reason, and processing continues.

- Given a record in the database has a null or unexpected value in a required field,  
  When the dashboard queries it,  
  Then the query handles the anomaly without crashing and flags it in the dashboard output.

- Given multiple records are being written in a batch,  
  When one record is malformed,  
  Then only that record is skipped; all valid records are persisted.

**Dependencies/assumptions:** Clarification answer Q11 (log, skip, warn, continue).

---

## US-07 — Label usage records with a workflow name

**Priority:** Should  
**Role:** Developer  
**Goal:** Attach a named workflow label to each tracked API call so usage can be attributed to a specific task or feature  
**Business value:** Enables meaningful breakdown in the dashboard and audit trail beyond just model-level aggregation

**Acceptance criteria:**

- Given the developer provides a workflow label when calling the hook,  
  When the record is written,  
  Then the workflow field contains the provided label.

- Given the developer does not provide a workflow label,  
  When the record is written,  
  Then the workflow field defaults to `"default"`.

- Given records with different workflow labels exist,  
  When the dashboard aggregates data,  
  Then each distinct workflow label appears as a separate segment.

**Dependencies/assumptions:** A-01 (workflow is caller-supplied, defaults to `"default"`); OQ-04.

---

## US-08 — View aggregated usage by model

**Priority:** Should  
**Role:** Team lead  
**Goal:** See total token consumption broken down by AI model across a selected date range  
**Business value:** Helps team leads understand which models are driving cost and make informed provider/model decisions

**Acceptance criteria:**

- Given records from multiple models exist,  
  When the dashboard is viewed,  
  Then each distinct model (e.g., `gpt-4o`, `claude-3-5-sonnet`) appears as a separate column with its total, prompt, and completion token counts.

- Given records exist from both OpenAI and Anthropic,  
  When aggregated,  
  Then the model names are presented as reported by the provider without normalisation.

**Dependencies/assumptions:** Clarification answer Q5 (OpenAI and Anthropic); US-04.

---

## US-09 — View aggregated usage by workflow

**Priority:** Should  
**Role:** Developer / Team lead  
**Goal:** See total token consumption broken down by workflow label across a selected date range  
**Business value:** Enables attribution of AI costs to specific features, tasks, or project phases

**Acceptance criteria:**

- Given records with various workflow labels exist,  
  When the dashboard aggregates data,  
  Then each distinct workflow label appears with its total token count.

- Given a workflow label of `"default"` exists,  
  When aggregated,  
  Then it is listed alongside named workflows and clearly labelled as `"default"`.

**Dependencies/assumptions:** US-07; A-01.

---

## ~~US-10 — Export usage data to CSV~~ (DROPPED)

**Status:** Dropped from Phase 1 scope on 2026-07-07 per human decision.  
**Reason:** CLI commands removed from Phase 1; dashboard is the sole interface. CSV export deferred to Phase 2.

---

## Traceability

**Intent:** Track and analyze AI token usage for project workflows — cost visibility and audit trail for OpenAI and Anthropic calls, surfaced via web UI dashboard (Marimekko chart), stored in SQLite.

| Story | Addresses intent dimension | Key NFRs | Key risks |
|-------|---------------------------|----------|-----------|
| US-01 | Capture (real-time hook) | NFR-PERF-03, NFR-REL-01 | R-02, R-04, R-09 |
| US-02 | Persist (SQLite storage) | NFR-PERF-02, NFR-REL-02, NFR-OPS-01 | R-01, R-10 |
| ~~US-03~~ | ~~Report (CLI summary)~~ | — | — |
| US-04 | Visualise (dashboard + Marimekko) | NFR-PERF-02, NFR-USE-02 | R-03, R-07, R-11 |
| US-05 | Analyse (date-range filter) | NFR-PERF-02 | R-07 |
| US-06 | Reliability (malformed records) | NFR-REL-01 | R-09 |
| US-07 | Attribution (workflow label) | — | R-05 |
| US-08 | Aggregation by model | NFR-PERF-02 | R-02 |
| US-09 | Aggregation by workflow | NFR-PERF-02 | R-05 |
| ~~US-10~~ | ~~Export (CSV)~~ | — | — |
