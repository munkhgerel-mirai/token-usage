# Token Usage Project Status

**Last Updated:** 2026-07-07

---

## Project Goal

Track and analyze AI token usage for project workflows.

---

## Current Status

**Phase:** CONSTRUCTION  
**Status:** B-05 COMPLETE — DASHBOARD BOLTS UNBLOCKED (B-06, B-07, B-08)

---

## Recent Decisions

- Project display name set to `Token Usage`, inferred from the repository/workspace name `token-usage`.
- Draft project intent set to `Track and analyze AI token usage for project workflows.`
- Reusable `*_TEMPLATE.md`, Copier default, methodology, and example placeholders remain intentionally templated.
- Git readiness baseline checked on 2026-07-07; working tree was clean before this setup slice.
- Full `ai-dlc-setup` validation completed on 2026-07-07.
- `README.md` updated for the Token Usage project on 2026-07-07.
- Placeholder app/test behavior replaced with Token Usage implementation on 2026-07-07; filenames retained for this narrow slice.
- Inception phase completed on 2026-07-07. Artifacts approved by human.
- CLI summary and CSV export removed from Phase 1 scope on 2026-07-07; web UI dashboard is the sole reporting interface.
- Units and Bolts completed on 2026-07-07. 3 Units and 9 Bolts approved by human.
- B-05 Technology Decision Gate completed on 2026-07-07. ADR-001 (FastAPI+Uvicorn+Jinja2) and ADR-002 (Plotly) approved by human. Matplotlib rejected due to tooltip limitation.

---

## Inception Artifacts

| Artifact | File | Status |
|----------|------|--------|
| Inception plan | `docs/01-inception/99-plans/inception_plan.md` | Complete — approved |
| Intent clarification | `docs/01-inception/01-intent-clarification/intent_clarification.md` | Complete |
| User stories | `docs/01-inception/02-user-stories/all_user_stories.md` | Complete — 8 active stories |
| NFRs | `docs/01-inception/03-nfrs/nfrs.md` | Complete — 15 NFRs |
| Risk register | `docs/01-inception/04-risks/risk_register.md` | Complete — 12 risks |
| Units composition | `docs/01-inception/05-units/units_composition.md` | Complete — 3 Units |
| Bolts plan | `docs/01-inception/06-bolts/bolts_plan.md` | Complete — 9 Bolts |
| Units and Bolts plan | `docs/01-inception/99-plans/units_and_bolts_plan.md` | Complete — approved |
| Technology decisions | `docs/02-construction/01-architecture/technology_decisions.md` | Complete — ADR-001, ADR-002 approved |

---

## Phase 1 Units

| Unit ID | Name | Stories | Status |
|---------|------|---------|--------|
| U-01 | Token Capture Infrastructure | US-01, US-02, US-06, US-07 | Ready for construction |
| U-02 | Dashboard Visualisation | US-04, US-05, US-08, US-09 | Blocked on B-05 (tech decision) |
| U-03 | Provider Adapters | US-01 (adapter logic) | Ready for construction |

**Dependency chain:** U-03 → U-01 → U-02

---

## Phase 1 Bolts

| Bolt | Unit | Title | Status | Parallel |
|------|------|-------|--------|----------|
| B-01 | U-03 | Provider Adapter Skeleton + OpenAI | Ready | Parallel with B-02 |
| B-02 | U-01 | SQLite Storage Layer | Ready | Parallel with B-01 |
| B-03 | U-01 | Real-Time Hook + Malformed Handling | Not started | After B-01, B-02 |
| B-04 | U-03 | Anthropic Adapter | Not started | Parallel with B-03 |
| B-05 | U-02 | Technology Decision Gate | **Complete** | — |
| B-06 | U-02 | Dashboard Data Query Layer | Ready (unblocked) | After B-02 |
| B-07 | U-02 | Marimekko Chart Component | Ready (unblocked) | Parallel with B-06 |
| B-08 | U-02 | Dashboard Web Server + Date Filter | Not started | After B-06, B-07 |
| B-09 | All | End-to-End Validation + NFR Verification | Not started | After all |

**Critical path:** B-01 → B-03 → B-06 → B-08 → B-09 (~14-18 h)

---

## Approved Technology Stack

| Decision | Choice | ADR | Status |
|----------|--------|-----|--------|
| Web framework | FastAPI + Uvicorn + Jinja2 | ADR-001 | Approved |
| Chart library | Plotly (pinned version) | ADR-002 | Approved |
| "Other" bucket threshold | Hardcoded 3% | ADR-002 | Approved |

---



**In scope:**
- Real-time hook capturing token usage from OpenAI and Anthropic SDK calls
- SQLite storage (local, configurable path)
- Web UI dashboard with Marimekko chart (usage by model and workflow)
- Date-range filtering in dashboard
- Malformed record handling (log, skip, warn)

**Out of scope (Phase 1):**
- CLI text summary or export commands
- Multi-user authentication and authorization
- Cloud deployment
- Billing system integrations
- Enforced quota rules or alerts
- Providers other than OpenAI and Anthropic
- Data retention/deletion policy enforcement

---

## High-Rated Risks

| ID | Risk | Mitigation owner |
|----|------|-----------------|
| R-02 | Provider SDK breaking changes | B-01, B-04 (adapter isolation + pinned deps) |
| R-05 | Workflow label not adopted by developers | B-03 (prominent API design) |

---

## Next Steps

1. **B-01** (parallel) — Provider Adapter Skeleton + OpenAI adapter (`src/adapters/`).
2. **B-02** (parallel) — SQLite Storage Layer (`src/storage.py`).
3. **B-03** (after B-01 + B-02) — Real-Time Hook + Malformed Record Handling (`src/hook.py`).
4. **B-04** (parallel with B-03) — Anthropic Adapter (`src/adapters/anthropic_adapter.py`).
5. Clean up placeholder filenames (`src/placeholder_app.py`, `tests/test_placeholder.py`) as first task of construction plan.
6. Review git remote before pushing Token Usage project commits.

---

## Risks / Blockers

- Remote still points at the AI-DLC template source; review before pushing Token Usage project commits.
- Source and test filenames still contain `placeholder`; contents are real Token Usage implementation/tests.
- No active blockers for construction — B-01, B-02 ready to start.
