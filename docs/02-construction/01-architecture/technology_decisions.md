# Technology Decisions — Token Usage

**Project:** Token Usage  
**Date:** 2026-07-07  
**Decision Scope:** B-05 Technology Decision Gate — web framework and Marimekko chart library for U-02 Dashboard Visualisation

---

## Decision Summary

| ADR ID | Decision Area | Title | Status | Confidence | Reversibility | Human Selection | Approval |
|--------|---------------|-------|--------|------------|---------------|-----------------|----------|
| ADR-001 | Framework | Web framework for local dashboard server | Approved | High | Medium | Selected | Human / 2026-07-07 |
| ADR-002 | Dependency | Marimekko chart library | Approved | High | Medium | Selected | Human / 2026-07-07 |

---

## Decision Drivers

| Driver | Source | Importance | Notes |
|--------|--------|------------|-------|
| Dashboard page load ≤ 3 s for 100 k records | NFR-PERF-02 | Must | Framework must not add significant overhead to data queries |
| Single-command launch within 5 s | NFR-USE-02 | Must | `token-usage dashboard` must start server and open browser with one command |
| No paid runtime dependencies | NFR-COST-01 | Must | All packages must be free and installable via pip |
| Interactive tooltip on chart hover | US-04 AC3 | Must | Tooltip must show model, workflow, prompt tokens, completion tokens, total tokens |
| Marimekko chart support | US-04 AC2 | Must | Column width proportional to model total; segment height proportional to workflow share |
| Date-range filter updates chart | US-05 | Must | Chart must re-render when user changes date range without full page reload |
| Python-only runtime | Q16 / A-03 | Must | No separate Node.js or other runtime |
| Chart library maturity | R-03 | Should | Avoid immature or unmaintained libraries |
| Dashboard UX readability | R-07 | Should | "Other" bucket for small segments; tooltip for exact values |
| Provider extensibility | NFR-MAINT-01 | Should | Framework choice must not couple presentation to provider logic |

---

## Candidate Comparison

### Web Framework

| Candidate | Fit | Risks | Cost | Operability | Reversibility | Notes |
|-----------|-----|-------|------|-------------|---------------|-------|
| **FastAPI** | High | Low | Free | High | Medium | ASGI async framework; excellent for serving JSON + HTML; Jinja2 templates or direct HTML; lightweight; single `uvicorn` server; easy single-command launch; widely maintained |
| Flask | High | Low | Free | High | Medium | WSGI sync framework; battle-tested; simpler than FastAPI; no async by default; slightly more boilerplate for JSON APIs; good option if async not needed |
| Streamlit | Medium | Medium | Free | Medium | Low | Opinionated data app framework; auto-rerun on state change; easy to build but tightly couples UI to Python script; difficult to customize layout for Marimekko; limited routing; high lock-in |
| Dash (Plotly) | Medium | Medium | Free (open core) | Medium | Low | Built on Flask + React; native Plotly integration; callbacks are opinionated; heavier than FastAPI; layout coupling makes it harder to maintain separately from data layer |

**Recommendation:** FastAPI — best fit for NFR-USE-02 (fast startup), NFR-PERF-02 (async request handling), and NFR-MAINT-01 (clean separation of data and presentation layers). Medium reversibility: switching to Flask is straightforward with modest effort.

### Chart Library

| Candidate | Fit | Risks | Cost | Operability | Reversibility | Notes |
|-----------|-----|-------|------|-------------|---------------|-------|
| **Plotly** | High | Low | Free | High | Medium | Native interactive charts in Python; renders to HTML/JS via `plotly.js`; custom Marimekko implementable via stacked bar with width scaling or `go.Bar` traces; built-in hover tooltip (US-04 AC3); date-range filter via `dcc.DatePickerRange` or JS; actively maintained; pip installable |
| Matplotlib | Low | High | Free | Low | High | Static image output (PNG/SVG); tooltip requires JS workaround (mpld3 or manual); Marimekko requires custom patch layout; not suitable for interactive browser dashboard without significant additional work; rejected for US-04 AC3 |
| Altair | Medium | Medium | Free | Medium | Medium | Vega-Lite based; declarative; interactive charts possible; Marimekko chart requires custom transform; less common for Marimekko; smaller ecosystem than Plotly for this use case |
| D3.js (via HTML template) | Medium | High | Free | Low | Low | Most flexible but requires JavaScript expertise; not Python-native; significantly increases implementation complexity; risk of scope creep |

**Recommendation:** Plotly — only candidate that natively satisfies US-04 AC3 (interactive tooltip) and supports a custom Marimekko layout in pure Python. Matplotlib explicitly rejected due to tooltip limitation.

---

## Human Selection Gate

| Gate Status | Selected Option | Selector / Date | Selection Rationale | Conditions | Downstream Authorization | Notes |
|-------------|-----------------|-----------------|---------------------|------------|--------------------------|-------|
| Selected | FastAPI | Human / 2026-07-07 | Async performance, clean separation of layers, easy single-command launch, free OSS | Must use `uvicorn` as ASGI server; Jinja2 for HTML templating | B-06, B-07, B-08 construction; `requirements.txt` / `pyproject.toml` dependency update | Human selected after reviewing Flask/FastAPI/Streamlit/Dash trade-offs |
| Selected | Plotly | Human / 2026-07-07 | Only candidate satisfying US-04 AC3 (interactive tooltip); native Marimekko support in Python; actively maintained | Custom Marimekko via `go.Bar` or equivalent Plotly traces; `plotly` pip package only (no Dash) | B-07, B-08 construction; `requirements.txt` / `pyproject.toml` dependency update | Matplotlib rejected by human due to tooltip limitation; Plotly selected as replacement |

Gate rules applied:
- ADR-001 and ADR-002 approved by human on 2026-07-07.
- Downstream construction (B-06, B-07, B-08) and dependency files are now authorized.

---

## ADR-001: FastAPI as Web Framework for Local Dashboard Server

- **Status:** Approved
- **Context:** U-02 Dashboard Visualisation requires a Python web framework to serve the local dashboard. The framework must support a single-command launch (NFR-USE-02), fast page load (NFR-PERF-02), and clean separation from the data query layer (NFR-MAINT-01). The dashboard is local-only (no cloud deployment in Phase 1).
- **Decision:** Use FastAPI with Uvicorn as the ASGI server and Jinja2 for HTML templating.
- **Human Selection Status:** Selected
- **Selected Option:** FastAPI + Uvicorn + Jinja2
- **Selector / Date:** Human / 2026-07-07
- **Selection Rationale:** Human selected FastAPI over Flask (sync-only, more boilerplate), Streamlit (high lock-in, layout coupling), and Dash (heavier, opinionated callbacks) after reviewing trade-offs.
- **Selection Conditions:** Must use `uvicorn` as ASGI server; Jinja2 for HTML template rendering; `plotly` renders chart to HTML string injected into the template.
- **Downstream Authorization:** B-06 (Dashboard Data Query Layer), B-07 (Marimekko Chart Component), B-08 (Dashboard Web Server + Date Filter) are authorized to implement against FastAPI. `requirements.txt` or `pyproject.toml` may add `fastapi`, `uvicorn`, and `jinja2` after ADR approval.
- **Rationale:** FastAPI provides async request handling aligned with NFR-PERF-02, lightweight startup aligned with NFR-USE-02, and clear route/handler separation aligned with NFR-MAINT-01. It is free, actively maintained, and pip installable (NFR-COST-01).
- **Alternatives Considered:** Flask (sync, more boilerplate, no async), Streamlit (opinionated, high lock-in, poor layout control for Marimekko), Dash (heavier, tightly coupled to Plotly Dash callbacks).
- **Consequences:** Uvicorn must be included as a dependency. HTML templating uses Jinja2. The `token-usage dashboard` entry point will start `uvicorn` and open the browser. Chart HTML is generated by Plotly and injected into the Jinja2 template.
- **Risks:** FastAPI + Uvicorn adds two dependencies (`fastapi`, `uvicorn`); both are free and widely used. Switching to Flask later is a medium-effort migration (route handlers are structurally similar).
- **Security / Privacy / Compliance Impact:** Low — local server only; no authentication required for Phase 1; no sensitive data exposed via HTTP beyond local loopback.
- **Operational Impact:** Low — single process, no daemon management required; `Ctrl+C` stops the server.
- **Cost Impact:** Free — `fastapi` and `uvicorn` are MIT-licensed and pip installable.
- **Migration / Rollback Impact:** Medium — switching to Flask requires rewriting route handlers and removing async; estimated 2-4 h effort.
- **Reversibility:** Medium
- **Confidence:** High
- **Related Units:** U-02
- **Related NFRs:** NFR-PERF-02, NFR-USE-02, NFR-MAINT-01, NFR-COST-01
- **Related Risks:** R-11
- **Related Design Artifacts:** `docs/01-inception/06-bolts/bolts_plan.md` (B-06, B-07, B-08)
- **Follow-Ups:**
  - Add `fastapi`, `uvicorn[standard]`, `jinja2` to `requirements.txt` or `pyproject.toml` (B-08)
  - Implement `token-usage dashboard` entry point using `uvicorn.run()` + `webbrowser.open()` (B-08)
  - Verify single-command cold-start time ≤ 5 s in B-09 validation
- **Approval:** Human / 2026-07-07

---

## ADR-002: Plotly as Marimekko Chart Library

- **Status:** Approved
- **Decision Area:** Dependency
- **Context:** U-02 Dashboard Visualisation requires a Python chart library capable of rendering a Marimekko chart with interactive tooltips in a browser (US-04). The chart must show each model as a column (width proportional to total tokens) and each workflow as a segment within the column (height proportional to workflow share), with a tooltip showing model, workflow, prompt tokens, completion tokens, and total tokens on hover (US-04 AC3).
- **Decision:** Use Plotly (`plotly` Python package) for all chart rendering. Implement the Marimekko chart using custom `go.Bar` traces with computed widths and offsets.
- **Human Selection Status:** Selected
- **Selected Option:** Plotly
- **Selector / Date:** Human / 2026-07-07
- **Selection Rationale:** Human initially selected Matplotlib but rejected it after reviewing the tooltip limitation for US-04 AC3. Human then selected Plotly as the replacement.
- **Selection Conditions:** Use `plotly` pip package only — do not use `dash` or `plotly-express` if it introduces Dash as a transitive dependency. Marimekko chart implemented via `go.Bar` or equivalent low-level Plotly traces.
- **Downstream Authorization:** B-07 (Marimekko Chart Component) and B-08 (Dashboard Web Server) are authorized to implement against Plotly. `requirements.txt` or `pyproject.toml` may add `plotly` after ADR approval.
- **Rationale:** Plotly is the only evaluated candidate that natively satisfies US-04 AC3 (interactive hover tooltip) in pure Python without additional JavaScript. It renders to self-contained HTML/JS via `plotly.offline.plot()` or `fig.to_html()`, which can be injected into the FastAPI/Jinja2 template. It is free, actively maintained, pip installable, and supports custom trace layouts sufficient for a Marimekko chart.
- **Alternatives Considered:** Matplotlib (rejected — static PNG/SVG, no native browser tooltip, requires mpld3 or manual JS for interactivity; tooltip AC3 cannot be met without significant additional work), Altair (medium fit — Marimekko requires custom Vega-Lite transform; smaller Marimekko ecosystem), D3.js via HTML template (high flexibility but requires JavaScript expertise; not Python-native; increases complexity significantly).
- **Consequences:** `plotly` added as a runtime dependency (~10 MB package). Chart is rendered as an HTML string and embedded in the Jinja2 template. The Marimekko layout requires custom computation of bar widths and x-offsets before passing to `go.Bar`. Date-range filtering is handled server-side (query layer rerun on filter change); Plotly re-renders the chart from new data.
- **Risks:** Marimekko chart is not a built-in Plotly chart type — custom layout computation is required (R-03 mitigated by Plotly's `go.Bar` flexibility). Large number of segments may cause readability issues (R-07 — mitigated by "other" bucket in B-07).
- **Security / Privacy / Compliance Impact:** Low — chart data is local usage metadata only (no PII per NFR-PRIV-01); rendered HTML is served on localhost only.
- **Operational Impact:** Low — chart rendered server-side as HTML string; no separate charting server required.
- **Cost Impact:** Free — `plotly` is MIT-licensed and pip installable.
- **Migration / Rollback Impact:** Medium — switching to Altair or D3.js would require rewriting the chart module (B-07); estimated 3-5 h effort.
- **Reversibility:** Medium
- **Confidence:** High
- **Related Units:** U-02
- **Related NFRs:** NFR-PERF-02, NFR-USE-02, NFR-COST-01, NFR-PRIV-01
- **Related Risks:** R-03, R-07
- **Related Design Artifacts:** `docs/01-inception/06-bolts/bolts_plan.md` (B-07, B-08); `docs/01-inception/02-user-stories/all_user_stories.md` (US-04)
- **Follow-Ups:**
  - Add `plotly` to `requirements.txt` or `pyproject.toml` (B-07)
  - Implement Marimekko layout computation (bar widths, x-offsets, hover text) in `src/chart.py` (B-07)
  - Implement "other" bucket for segments below threshold (B-07, R-07 mitigation)
  - Verify tooltip shows all required fields per US-04 AC3 in B-09 validation
- **Approval:** Human / 2026-07-07

---

## Rejected or Deferred Options

| Option | Status | Reason | Revisit Trigger |
|--------|--------|--------|-----------------|
| Matplotlib | Rejected | Static image output; tooltip (US-04 AC3) cannot be satisfied without significant JS workaround | If US-04 AC3 is removed from scope |
| Flask | Deferred | Viable alternative to FastAPI; lacks async; more boilerplate | If FastAPI causes unexpected issues |
| Streamlit | Rejected | High lock-in; opinionated layout incompatible with custom Marimekko; poor separation of concerns | If project shifts to rapid data app prototyping |
| Dash (Plotly) | Rejected | Heavier than FastAPI; tightly coupled callbacks; Dash-specific patterns increase lock-in | If standalone Plotly proves insufficient |
| Altair | Deferred | Viable alternative to Plotly; smaller Marimekko ecosystem | If Plotly custom trace proves too complex |
| D3.js | Rejected | Requires JavaScript expertise; not Python-native; out of scope for Python-only constraint | If project introduces a separate front-end build |

---

## Open Questions

| ID | Question | Owner | Needed By | Resolution |
|----|----------|-------|-----------|------------|
| OQ-TD-01 | Should `plotly` be pinned to a specific version to reduce R-03 risk? | Construction (B-07) | Before B-07 starts | **Resolved 2026-07-07:** Yes — pin `plotly` to a specific version in `requirements.txt` / `pyproject.toml` |
| OQ-TD-02 | Should the Marimekko "other" bucket threshold be configurable or hardcoded? | Construction (B-07) | Before B-07 starts | **Resolved 2026-07-07:** Hardcoded at 3% for Phase 1; configurable deferred to Phase 2 |
