# Token Usage Project Status

**Last Updated:** 2026-07-07  
**Status Note:** B-01, B-02, B-03, B-04 complete. 60 tests passing. Ready for B-06/B-07/B-08 dashboard construction.

---

## Project Goal

Track and analyze AI token usage for project workflows.

---

## Current Status

**Phase:** CONSTRUCTION  
**Status:** B-01, B-02, B-03, B-04 COMPLETE — READY FOR B-06/B-07/B-08 DASHBOARD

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
- B-05 Technology Decision Gate completed on 2026-07-07. ADR-001 (FastAPI+Uvicorn+Jinja2) and ADR-002 (Plotly) approved by human.
- B-01, B-02 completed on 2026-07-07. Placeholder filenames cleaned up, B-01 adapters (base + OpenAI), B-02 storage (SQLite, WAL, aggregation) implemented with 17 new tests; 38 total tests passing.
- B-03 completed on 2026-07-07. Real-time hook (`src/hook.py`) implemented with decorator, direct-response, and context-manager scoped wrapping modes; workflow label support; malformed/storage-error handling; 13 hook tests; 51 total tests passing.
- B-04 code generation plan created and approved on 2026-07-07 at `docs/02-construction/02-design-plan/code_generation_plan_b04.md`.
- B-04 completed on 2026-07-07. Anthropic adapter (`src/adapters/anthropic_adapter.py`) implemented with dict/object response parsing, package export, hook integration test, 17 adapter tests, 14 hook tests, and 60 total tests passing.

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
| Code generation | `docs/02-construction/02-design-plan/code_generation_plan_b01_b02.md` | Complete — B-01, B-02 approved |
| Code generation B-03 | `docs/02-construction/02-design-plan/code_generation_plan_b03.md` | Complete — B-03 approved |
| Code generation B-04 | `docs/02-construction/02-design-plan/code_generation_plan_b04.md` | Complete — B-04 approved |
| Code generation report | `docs/02-construction/04-code-generation/code_generation_report.md` | Complete |
| Test results | `docs/02-construction/04-code-generation/test_results.md` | Complete — 60 tests passing |

---

## Phase 1 Units

| Unit ID | Name | Stories | Status |
|---------|------|---------|--------|
| U-01 | Token Capture Infrastructure | US-01, US-02, US-06, US-07 | **Construction complete (B-01, B-02, B-03)** |
| U-02 | Dashboard Visualisation | US-04, US-05, US-08, US-09 | Ready (unblocked by B-05) |
| U-03 | Provider Adapters | US-01 (adapter logic) | **Construction complete (B-01, B-04)** |

**Dependency chain:** U-03 (complete) → U-01 (complete) → U-02

---

## Phase 1 Bolts

| Bolt | Unit | Title | Status | Parallel |
|------|------|-------|--------|----------|
| B-01 | U-03 | Provider Adapter Skeleton + OpenAI | Complete | — |
| B-02 | U-01 | SQLite Storage Layer | Complete | — |
| B-03 | U-01 | Real-Time Hook + Malformed Handling | **Complete** | — |
| B-04 | U-03 | Anthropic Adapter | Complete | — |
| B-05 | U-02 | Technology Decision Gate | Complete | — |
| B-06 | U-02 | Dashboard Data Query Layer | Ready | After B-02 |
| B-07 | U-02 | Marimekko Chart Component | Ready | Parallel with B-06 |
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

1. **B-06** (after B-02 + B-05) — Dashboard Data Query Layer.
2. **B-07** (after B-05) — Marimekko Chart Component.
3. **B-08** (after B-06 + B-07) — Dashboard Web Server + Date Filter.
4. **B-09** (after all prior Bolts) — End-to-End Validation + NFR Verification.

---

## Risks / Blockers

- No placeholder filenames remaining (renamed in B-01/B-02).
- Remote now points at `https://github.com/munkhgerel-mirai/token-usage.git`.
- No technical blockers — dashboard Bolts are ready to plan/execute under their approved dependencies.
