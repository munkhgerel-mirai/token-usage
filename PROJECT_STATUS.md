# Token Usage Project Status

**Last Updated:** 2026-07-07

---

## Project Goal

Track and analyze AI token usage for project workflows.

---

## Current Status

**Phase:** INCEPTION  
**Status:** INCEPTION COMPLETE — READY FOR UNITS

---

## Recent Decisions

- Project display name set to `Token Usage`, inferred from the repository/workspace name `token-usage`.
- Draft project intent set to `Track and analyze AI token usage for project workflows.`
- Reusable `*_TEMPLATE.md`, Copier default, methodology, and example placeholders remain intentionally templated.
- Git readiness baseline checked on 2026-07-07; working tree was clean before this setup slice.
- Full `ai-dlc-setup` validation completed on 2026-07-07; required folders, root governance artifacts, skill pack files, and reusable templates are present.
- Human confirmed on 2026-07-07 that the draft intent is correct.
- Human confirmed on 2026-07-07 that this repository is the Token Usage project.
- Concrete AI-DLC/Copier metadata files were created for the Token Usage project using template `v0.2.1`.
- Human reviewed the root `.gitignore` on 2026-07-07.
- `README.md` was updated for the Token Usage project on 2026-07-07.
- Placeholder app/test behavior was replaced with Token Usage implementation and behavior tests on 2026-07-07; filenames were retained for this narrow slice.
- Inception phase completed on 2026-07-07. Artifacts approved by human.
- CLI summary and CSV export commands explicitly removed from Phase 1 scope on 2026-07-07 per human decision; web UI dashboard is the sole reporting interface.

---

## Inception Artifacts

| Artifact | File | Status |
|----------|------|--------|
| Inception plan | `docs/01-inception/99-plans/inception_plan.md` | Complete — approved |
| Intent clarification | `docs/01-inception/01-intent-clarification/intent_clarification.md` | Complete |
| User stories | `docs/01-inception/02-user-stories/all_user_stories.md` | Complete — 8 active stories |
| NFRs | `docs/01-inception/03-nfrs/nfrs.md` | Complete — 15 NFRs |
| Risk register | `docs/01-inception/04-risks/risk_register.md` | Complete — 12 risks |

---

## Phase 1 Scope (Approved)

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

## Key Open Questions (Deferred to Construction)

| ID | Question |
|----|----------|
| OQ-01 | Web framework for dashboard UI (Flask, Streamlit, or other) — resolved at technology decision gate |
| OQ-04 | Workflow label convention — caller-supplied string; defaults to `"default"` |
| OQ-05 | Marimekko chart metric — total tokens primary; prompt/completion drill-down deferred |

---

## High-Rated Risks

| ID | Risk | Mitigation owner |
|----|------|-----------------|
| R-02 | Provider SDK breaking changes | Construction — adapter isolation + pinned deps |
| R-05 | Workflow label not adopted by developers | Construction — prominent API design |

---

## Next Steps

1. Run `ai-dlc-units` skill to decompose the intent into Units (bounded work blocks).
2. Complete technology decision gate (OQ-01: web framework + Marimekko chart library).
3. Clean up placeholder filenames (`src/placeholder_app.py`, `tests/test_placeholder.py`) as first task of construction plan.
4. Review git remote before pushing Token Usage project commits.

---

## Risks / Blockers

- Remote still points at the AI-DLC template source; review before pushing Token Usage project commits.
- Source and test filenames still contain `placeholder`; contents are real Token Usage implementation/tests.
- Technology decisions (web framework, chart library) require a recorded Human Selection Gate before ADR approval or downstream use.
