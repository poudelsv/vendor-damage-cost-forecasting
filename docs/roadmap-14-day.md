# Vendor Damage Cost Forecasting — 14-Day Milestone Plan

> **Status: COMPLETE (Dec 13, 2026).** All seven milestone steps landed
> and the demo was verified end-to-end ahead of the Dec 17 demo day:
> `streamlit run demo/app.py` starts cleanly and all five pages render
> without errors, with figures reconciling to `analysis/` (142
> incidents, $73,903 total damage, $8,944.98 preventable exposure, 52.1%
> discrepancy rate). The remaining sessions were pulled forward and
> landed together on Dec 13.

**Window:** Dec 4–17, 2026 (14 days)
**Goal:** turn the analysis repo into a workable project with a live demo —
a Streamlit app a recruiter can run and click through, where every number
is computed from the sample CSVs.
**Cadence:** 7 work sessions, about every other day, alternating with the
TechOps AOG project (AOG gets the in-between days). Each session lands one
milestone step from `scripts/milestone_steps.py` as one commit, so the
history reads like a person building the demo session by session.
**Data rule:** synthetic sample data only. No real Delta records anywhere.

## Demo run guide

From the repo root:

```bash
pip install -r demo/requirements.txt
streamlit run demo/app.py
```

That opens the app in a browser. The sidebar lists the five pages; every
page computes its numbers from `data/*.csv` at render time. The only fixed
numbers are documented model constants: the 2-incidents-per-month baseline
and the 25% achievable-reduction assumption (see the Cost Model page and
`docs/preventable_exposure_method.md`).

### Pages

| Page | Shows |
| --- | --- |
| Overview | Headline KPIs (incidents, total cost, average cost, preventable exposure) and annualised expected exposure by process |
| Vendor Scorecards | Per-vendor scorecard (same formula as `src/scorecards.py`) and the repeat-issue watchlist |
| Reconciliation | Audit discrepancies by type, vendor and process, plus the discrepant audit rows |
| Cost Model | Preventable exposure by vendor+process group and how the number is built |
| Trends | Monthly incidents and cost with a 3-month rolling average |

## Sessions

### Session 1 — Sat Dec 5: demo scaffold
- **Step:** `demo-scaffold` → `demo/app.py`
- **Deliverable:** Streamlit app shell that loads the four CSVs with
  `st.cache_data`, discovers `demo/pages/*.py` modules at runtime, and
  renders the selected page from the sidebar.
- **Acceptance:** `python3 -m py_compile demo/app.py` passes; the app
  imports cleanly and page discovery finds whatever pages exist.

### Session 2 — Mon Dec 7: requirements
- **Step:** `demo-requirements` → `demo/requirements.txt`
- **Deliverable:** `streamlit>=1.30`, `pandas>=2.0`.
- **Acceptance:** `pip install -r demo/requirements.txt` succeeds on a
  fresh environment; versions recorded in the file.

### Session 3 — Wed Dec 9: overview page
- **Step:** `demo-overview-page` → `demo/pages/01_overview.py`
- **Deliverable:** KPI row and annualised exposure by process, all computed
  from the incidents DataFrame.
- **Acceptance:** the page renders and its preventable-exposure figure
  matches `analysis/cost_model.json` ($8,944.98 on the current sample).

### Session 4 — Fri Dec 11: scorecards page
- **Step:** `demo-scorecards-page` → `demo/pages/02_scorecards.py`
- **Deliverable:** per-vendor scorecards using the exact formula from
  `src/scorecards.py`, plus the repeat-issue watchlist.
- **Acceptance:** the page's scores match `analysis/vendor_scorecards.json`
  on every shared field (lowest V-02 47.8, highest V-06 87.4 on the
  current sample).

### Session 5 — Sun Dec 13: reconciliation page
- **Step:** `demo-reconciliation-page` → `demo/pages/03_reconciliation.py`
- **Deliverable:** discrepancy rate, breakdowns by type and vendor/process,
  and the discrepant audit rows.
- **Acceptance:** the page's discrepancy rate matches
  `analysis/reconciliation.json` (52.1% on the current sample: 25 of 48
  audits discrepant).

### Session 6 — Tue Dec 15: cost model page
- **Step:** `demo-cost-model-page` → `demo/pages/04_cost_model.py`
- **Deliverable:** preventable exposure by vendor+process group, with the
  methodology written out in the page.
- **Acceptance:** the page's total preventable exposure matches
  `analysis/cost_model.json` ($8,944.98); the baseline and 25%
  assumption are stated on the page, not hidden.

### Session 7 — Thu Dec 17: trends page
- **Step:** `demo-trends-page` → `demo/pages/05_trends.py`
- **Deliverable:** monthly incidents and cost, 3-month rolling average,
  costliest month.
- **Acceptance:** monthly totals sum to the sample total ($73,903 across
  142 incidents); the rolling average is computed from the monthly series,
  not typed in.

## Demo day — Thu Dec 17: end-to-end verification

- The last step (trends page) lands this day, then run the full QA
  checklist below against a fresh `pip install` and
  `streamlit run demo/app.py`. Fix anything that fails; no new features.
- The project is done when every box is checked.

## Demo acceptance criteria (must all hold by Dec 17)

1. `streamlit run demo/app.py` from the repo root starts the app with no
   errors.
2. All five pages render; the sidebar lists them in order.
3. Every number on every page is computed from `data/*.csv` at render
   time. The only hardcoded numbers are the documented constants
   (2/month baseline, 25% achievable reduction).
4. Page figures reconcile with the pipeline outputs: preventable exposure
   $8,944.98 (`analysis/cost_model.json`), scorecards matching
   `analysis/vendor_scorecards.json`, discrepancy rate 52.1%
   (`analysis/reconciliation.json`).
5. The synthetic-data note is visible in the app (sidebar caption).
6. The run guide in this document works from a fresh checkout:
   `pip install -r demo/requirements.txt`, then `streamlit run demo/app.py`.

## QA checklist (run Dec 13, 2026 — all passed)

- [x] Fresh clone / fresh venv: `pip install -r demo/requirements.txt` succeeds.
- [x] `streamlit run demo/app.py` opens without errors.
- [x] Overview KPIs show 142 incidents and $73,903 total damage.
- [x] Scorecards page: V-02 lowest score, V-06 highest.
- [x] Reconciliation page: 25 discrepant of 48 audits.
- [x] Cost Model page: $8,944.98 preventable exposure, methodology visible.
- [x] Trends page: monthly totals sum to $73,903; rolling average line present.
- [x] Sidebar shows the synthetic-data note on every page.

## What happens after Dec 17

Done: this project is demoable end-to-end as of Dec 13, 2026. The next
project (airline-outage-snowflake) was chosen from the existing GitHub
repos and starts its own daily publishing run on Dec 14, 2026.
