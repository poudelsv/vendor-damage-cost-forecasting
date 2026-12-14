"""Monthly trends: incident volume, cost and rolling average."""

import pandas as pd
import streamlit as st

TITLE = "Trends"


def render(ctx):
    inc = ctx["incidents"]
    st.title("Monthly Trends")
    st.write(
        "Incident volume and damage cost by month. The 3-month rolling "
        "average smooths the noise, so it is the line that goes into the "
        "stakeholder summary."
    )
    monthly = inc.copy()
    monthly["incident_date"] = pd.to_datetime(monthly["incident_date"])
    monthly["month"] = monthly["incident_date"].dt.to_period("M").astype(str)
    by_month = (
        monthly.groupby("month")["damage_cost_usd"]
        .agg(["count", "sum"])
        .reset_index()
        .rename(columns={"count": "incidents", "sum": "total_cost_usd"})
    )
    by_month["rolling_3mo_avg_cost_usd"] = (
        by_month["total_cost_usd"].rolling(3, min_periods=1).mean().round(2)
    )
    worst = by_month.loc[by_month["total_cost_usd"].idxmax()]
    col1, col2, col3 = st.columns(3)
    col1.metric("Months in sample", f"{len(by_month)}")
    col2.metric("Costliest month", f"{worst['month']}")
    col3.metric(
        "Costliest month total",
        f"${worst['total_cost_usd']:,.2f} ({int(worst['incidents'])} incidents)",
    )
    st.subheader("Damage cost by month")
    st.line_chart(
        by_month.set_index("month")[["total_cost_usd", "rolling_3mo_avg_cost_usd"]]
    )
    st.subheader("Incidents by month")
    st.bar_chart(by_month.set_index("month")["incidents"])
    st.dataframe(by_month)
