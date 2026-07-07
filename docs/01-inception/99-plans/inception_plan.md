# Inception Plan — Token Usage

**Skill:** ai-dlc-inception  
**Created:** 2026-07-07  
**Status:** APPROVED — IN EXECUTION  
**Approved:** 2026-07-07

---

## Intent

Track and analyze AI token usage for project workflows.

---

## Scope

This plan covers the full AI-DLC Inception phase for the Token Usage project:
clarifying the intent, producing user stories, NFRs, and a risk register,
and obtaining human approval before decomposing into Units.

---

## Checkboxes

- [x] **Step 1 — Plan created and approved**
  Ask clarifying questions in this plan; wait for explicit human approval before executing any artifact work.

- [x] **Step 2 — Intent clarification**
  Ask categorized clarifying questions; document answers and assumptions in
  `docs/01-inception/01-intent-clarification/intent_clarification.md`.

- [x] **Step 3 — User stories**
  Write prioritized user stories with testable acceptance criteria in
  `docs/01-inception/02-user-stories/all_user_stories.md`.

- [x] **Step 4 — NFRs**
  Define measurable NFRs using the NFR catalog in
  `docs/01-inception/03-nfrs/nfrs.md`.

- [x] **Step 5 — Risk register**
  Create a categorized risk register with mitigation ideas in
  `docs/01-inception/04-risks/risk_register.md`.

- [x] **Step 6 — Link and exit-criteria review**
  Cross-link stories, NFRs, and risks to the clarified intent;
  confirm exit criteria are met; request human approval before moving to Units.

  **Exit criteria check (completed 2026-07-07):**

  - [x] Intent is clarified enough to decompose into Units — yes; scope boundary, providers, storage, UI, and Phase 1 success criterion are all defined. CLI removed from scope (2026-07-07).
  - [x] User stories have priorities and acceptance criteria — yes; 8 active stories (US-03 and US-10 dropped), all with priority, role, goal, business value, and Given/When/Then AC.
  - [x] NFR catalog categories all addressed — yes; 15 NFRs across 9 applicable categories; Compliance and NFR-USE-01 marked Not applicable with human-validated rationale.
  - [x] Risks include mitigation ideas — yes; 12 risks with mitigation, owner, and review trigger. All updated to reflect CLI removal.
  - [x] Open questions documented — yes; OQ-01 to OQ-05 and A-01 to A-07 recorded in intent clarification.
  - [x] All artifacts cross-linked — yes; traceability sections appended to all four artifact documents and updated for scope change.
  - [x] **Human approval recorded before moving to Units** — APPROVED 2026-07-07

- [x] **Step 7 — PROJECT_STATUS.md update**
  Record phase advancement and decisions.

- [x] **Step 8 — Session log and commit**
  Write session log; commit all inception artifacts.

---

## Clarifying Questions (to be answered before execution begins)

The following questions are pre-posed to the human so that answers can be
captured in the intent clarification document during Step 2.
Answer as many as you can; open items will be recorded as assumptions.

### A. Users and Stakeholders

1. Who are the primary users of this tool? (e.g., individual developers, team leads, project managers, CI pipelines)
2. Are there secondary consumers of the data? (e.g., dashboards, billing systems, reports)

### B. Business Outcomes

3. What is the primary business problem being solved? (e.g., cost visibility, quota management, audit trail, planning)
4. What does "success" look like after the first useful version is shipped?

### C. Scope and Non-Scope

5. Which AI providers or APIs should be tracked? (e.g., Amazon Bedrock, OpenAI, Anthropic, all via a common log format)
6. Is ingestion of usage data in-scope (e.g., parsing API responses, reading log files, a CLI), or is storage/query the focus?
7. Should the tool aggregate across projects, workflows, or date ranges?
8. What is explicitly out of scope for now?

### D. Workflows and Edge Cases

9. How does token usage data enter the system? (e.g., user runs a CLI command pointing at a log file, real-time hook, manual CSV upload)
10. What are the key output formats? (e.g., terminal summary, CSV export, JSON, future web UI)
11. What happens when records are malformed or incomplete?

### E. Data and Integrations

12. Where is usage data stored? (e.g., local files, SQLite, remote DB, S3)
13. Are there existing data sources the tool must read? (e.g., log files already being produced by the placeholder implementation)
14. Should the tool integrate with any external systems? (e.g., cost APIs, project management tools)

### F. Constraints and Assumptions

15. What runtime/deployment target is expected? (e.g., local CLI only, Docker, Lambda, web service)
16. Are there technology constraints? (e.g., Python-only, no new dependencies)
17. What are the expected data volumes? (records per day, total records at scale)

### G. Compliance and Policy

18. Does token usage data contain any personal or sensitive information?
19. Are there retention or deletion requirements?
20. Are there cost ceilings or quota rules the tool itself should enforce or report on?

---

## Approval Request

**Please review the plan and clarifying questions above.**

Reply with:
- Approval (e.g., "approved" or "proceed") — I will then execute step by step.
- Answers to as many of the clarifying questions as you can; I will record open items as assumptions.
- Any corrections to scope, questions, or checkboxes.

Do not proceed until explicit approval is received.
