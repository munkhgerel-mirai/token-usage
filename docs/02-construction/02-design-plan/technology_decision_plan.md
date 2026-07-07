# Technology Decision Plan — B-05

**Bolt:** B-05 — Technology Decision Gate  
**Unit:** U-02 — Dashboard Visualisation  
**Skill:** ai-dlc-technology-decision  
**Created:** 2026-07-07  
**Status:** APPROVED — IN EXECUTION  
**Approved:** 2026-07-07  
**Selection:** FastAPI (web framework) + Plotly (chart library)

---

## Decision Scope

This plan covers **two technology decisions** required to unblock U-02 Dashboard Visualisation Bolts (B-06, B-07, B-08):

1. **Web framework** — Python-based framework for serving the local dashboard
2. **Marimekko chart library** — visualization library for rendering the Marimekko chart

---

## Decision Required Now or Defer?

**Required now.** B-06 (Dashboard Data Query Layer), B-07 (Marimekko Chart Component), and B-08 (Dashboard Web Server) cannot proceed without these choices.

---

## Checkboxes

- [x] **Step 1 — Plan created and approved**
  Request explicit human approval before executing any evaluation work.

- [x] **Step 2 — Review decision drivers**
- [x] **Step 3 — Identify candidate options**
- [x] **Step 4 — Compare candidates**
- [x] **Step 5 — Human Selection Gate**
  Human selected FastAPI + Plotly on 2026-07-07. Gate status: Selected. Recorded in ADR-001 and ADR-002.
- [x] **Step 6 — Record ADR entries**
  ADR-001 (FastAPI) and ADR-002 (Plotly) written in `docs/02-construction/01-architecture/technology_decisions.md`.
- [x] **Step 7 — Link ADRs**
  Both ADRs linked to U-02, NFRs, risks, and Bolts (B-06, B-07, B-08).

- [x] **Step 8 — Request ADR approval**
  ADR-001 (FastAPI) and ADR-002 (Plotly) approved by human on 2026-07-07. OQ-TD-01 resolved (pin plotly version). OQ-TD-02 resolved (hardcoded 3% threshold). Both decisions are now binding.

- [x] **Step 9 — PROJECT_STATUS.md update**
- [x] **Step 10 — Session log and commit**

---

## Decision Drivers (Pre-Review Summary)

From the approved artifacts:

**NFRs:**
- NFR-PERF-02: Dashboard page load ≤ 3 s for up to 100 k records
- NFR-USE-02: Dashboard launches with a single command within 5 s
- NFR-COST-01: No paid runtime dependencies

**Risks:**
- R-03: Marimekko chart library immaturity or lack of maintenance
- R-07: Dashboard UX readability with many segments
- R-11: Web framework tech decision delayed (this Bolt resolves it)

**Constraints:**
- Python-only (Q16)
- Local web server only (Q15)
- No paid dependencies (NFR-COST-01)
- Free, open-source packages installable via pip (NFR-COST-01)

**User stories:**
- US-04: View usage dashboard with Marimekko chart
- US-05: Filter dashboard by date range
- US-08: View aggregated usage by model
- US-09: View aggregated usage by workflow

---

## Candidate Options (Placeholder — filled in Step 3)

### Web Framework Candidates

1. Flask
2. FastAPI
3. Streamlit
4. Dash (Plotly)
5. Defer/no-decision

### Chart Library Candidates

1. Plotly
2. Matplotlib (custom Marimekko)
3. Altair
4. Seaborn + manual layout
5. D3.js via HTML template
6. Defer/no-decision

---

## Approval Request

**Please review the plan scope and decision drivers above.**

Reply with:
- Approval (e.g., "approved" or "proceed") — I will then execute step by step.
- Any corrections to scope, constraints, or checkboxes.

Do not proceed until explicit approval is received.
