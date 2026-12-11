"""Overview: headline KPIs and exposure by process."""

import pandas as pd
import streamlit as st

TITLE = "Overview"

# Documented model constants (see demo/pages/04_cost_model.py):
# 2 incidents per month is the baseline; 25% of the excess is assumed
# preventable through corrective action.
BASELINE_PER_MONTH = 2
ACHIEVABLE_REDUCTION = 0.25


def _preventable_exposure(incidents):
    """Excess cost above the baseline in recurring vendor+process groups."""
    n_months = incidents["incident_date"].dt.to_period("M").nunique()
    baseline = BASELINE_PER_MONTH * n_months
    total = 0.0
    for (_, _), group in incidents.groupby(["vendor_id", "process"])["damage_cost_usd"]:
        if len(group) > baseline:
            total += (len(group) - baseline) * group.mean() * ACHIEVABLE_REDUCTION
    return total


def render(ctx):
    inc = ctx["incidents"].copy()
    inc["incident_date"] = pd.to_datetime(inc["incident_date"])
    st.title("Vendor Damage Cost Forecasting")
    st.write(
        "Financial exposure from vendor safety audits, ramp incidents and "
        "damage costs. All figures are computed from the synthetic sample "
        "data in data/*.csv."
    )
    total_cost = inc["damage_cost_usd"].sum()
    preventable = _preventable_exposure(inc)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Incidents", f"{len(inc)}")
    col2.metric("Total damage cost", f"${total_cost:,.2f}")
    col3.metric("Average cost per incident", f"${inc['damage_cost_usd'].mean():,.2f}")
    col4.metric("Preventable exposure", f"${preventable:,.2f}")

    st.subheader("Annualised expected exposure by process")
    st.write(
        "Annualised exposure = average damage cost x monthly frequency x 12. "
        "This is the process ranking that drives the vendor review."
    )
    n_months = inc["incident_date"].dt.to_period("M").nunique()
    by_proc = inc.groupby("process")["damage_cost_usd"].agg(["count", "mean", "sum"])
    by_proc["annualised_exposure_usd"] = (
        by_proc["mean"] * (by_proc["count"] / n_months) * 12
    ).round(2)
    by_proc = by_proc.sort_values("annualised_exposure_usd", ascending=False)
    st.bar_chart(by_proc["annualised_exposure_usd"])
    st.dataframe(
        by_proc.reset_index().rename(
            columns={
                "count": "incidents",
                "mean": "avg_cost_usd",
                "sum": "total_cost_usd",
            }
        )
    )
