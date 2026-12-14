"""Cost model: expected exposure and preventable exposure.

Replicates src/cost_model.py. The only fixed numbers are the documented
model constants below; everything else is computed from the CSVs.
"""

import pandas as pd
import streamlit as st

TITLE = "Cost Model"

# Documented model constants (see docs/preventable_exposure_method.md):
# 2 incidents per vendor+process group per month is the baseline, and
# 25% of the excess is assumed preventable through corrective action.
BASELINE_PER_MONTH = 2
ACHIEVABLE_REDUCTION = 0.25


def _preventable_by_group(incidents):
    n_months = incidents["incident_date"].dt.to_period("M").nunique()
    baseline = BASELINE_PER_MONTH * n_months
    rows = []
    for (vendor_id, process), group in incidents.groupby(["vendor_id", "process"]):
        if len(group) > baseline:
            avg = group["damage_cost_usd"].mean()
            rows.append(
                {
                    "vendor_id": vendor_id,
                    "process": process,
                    "incidents": len(group),
                    "avg_cost_usd": round(avg, 2),
                    "excess_incidents": len(group) - baseline,
                    "preventable_exposure_usd": round(
                        (len(group) - baseline) * avg * ACHIEVABLE_REDUCTION, 2
                    ),
                }
            )
    rows.sort(key=lambda r: -r["preventable_exposure_usd"])
    return rows, baseline


def render(ctx):
    inc = ctx["incidents"].copy()
    inc["incident_date"] = pd.to_datetime(inc["incident_date"])
    st.title("Cost Model: Expected and Preventable Exposure")
    st.write(
        "Expected exposure = average damage cost x incident frequency. "
        "Preventable exposure is the excess above a baseline of "
        "2 incidents per month in recurring vendor+process groups, priced "
        "at the group's average damage cost and multiplied by a 25% "
        "achievable-reduction assumption. The 25% is an assumption to "
        "revisit with stakeholders, not a measured saving."
    )
    rows, baseline = _preventable_by_group(inc)
    total_preventable = sum(r["preventable_exposure_usd"] for r in rows)
    total_cost = inc["damage_cost_usd"].sum()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total damage cost", f"${total_cost:,.2f}")
    col2.metric("Preventable exposure", f"${total_preventable:,.2f}")
    col3.metric(
        "Preventable share of total",
        f"{100 * total_preventable / total_cost:.1f}%",
    )
    st.subheader("Preventable exposure by vendor and process")
    st.write(
        f"Baseline is {baseline} incidents per group over the sample "
        f"period. Only groups above the baseline appear here."
    )
    st.dataframe(rows)
    st.subheader("How the number is built")
    st.write(
        "1. Group incidents by vendor and process. "
        "2. For each group above the baseline, count the excess incidents. "
        "3. Price the excess at the group's average damage cost. "
        "4. Multiply by 25% — the share assumed preventable through "
        "corrective action. Full write-up: "
        "docs/preventable_exposure_method.md."
    )
