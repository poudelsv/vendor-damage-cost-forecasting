"""Vendor scorecards and watchlist.

The score replicates src/scorecards.py exactly:
score = max(0, 100 - discrepancy_rate * 30 - min(30, total_cost / 2000)
            - incidents * 0.5)
so the demo and the pipeline can never disagree.
"""

import streamlit as st

TITLE = "Vendor Scorecards"


def _scorecards(ctx):
    inc = ctx["incidents"]
    aud = ctx["audits"]
    vendors = ctx["vendors"].set_index("vendor_id")
    cards = []
    for vendor_id in sorted(inc["vendor_id"].unique()):
        group = inc[inc["vendor_id"] == vendor_id]
        vendor_audits = aud[aud["vendor_id"] == vendor_id]
        cost = group["damage_cost_usd"].sum()
        disc_rate = (
            (vendor_audits["discrepancy_type"] != "match").mean()
            if len(vendor_audits)
            else 0.0
        )
        score = round(
            max(0, 100 - disc_rate * 30 - min(30, cost / 2000) - len(group) * 0.5),
            1,
        )
        cards.append(
            {
                "vendor_id": vendor_id,
                "vendor_name": vendors.loc[vendor_id, "vendor_name"]
                if vendor_id in vendors.index
                else vendor_id,
                "primary_process": vendors.loc[vendor_id, "primary_process"]
                if vendor_id in vendors.index
                else "",
                "incidents": len(group),
                "total_cost_usd": round(cost, 2),
                "avg_cost_usd": round(group["damage_cost_usd"].mean(), 2),
                "audits": len(vendor_audits),
                "discrepancy_rate_pct": round(disc_rate * 100, 1),
                "score_0_100": score,
            }
        )
    cards.sort(key=lambda c: -c["total_cost_usd"])
    return cards


def render(ctx):
    inc = ctx["incidents"]
    aud = ctx["audits"]
    st.title("Vendor Scorecards")
    st.write(
        "One row per vendor: incident volume, damage cost, audit "
        "discrepancy rate and the 0-100 score from src/scorecards.py. "
        "Lower score means higher risk."
    )
    cards = _scorecards(ctx)
    worst = min(cards, key=lambda c: c["score_0_100"])
    best = max(cards, key=lambda c: c["score_0_100"])
    col1, col2, col3 = st.columns(3)
    col1.metric("Vendors scored", f"{len(cards)}")
    col2.metric("Lowest score", f"{worst['score_0_100']} ({worst['vendor_id']})")
    col3.metric("Highest score", f"{best['score_0_100']} ({best['vendor_id']})")
    st.subheader("Scorecards")
    st.dataframe(cards)

    st.subheader("Watchlist: vendors with repeat operational issues")
    st.write(
        "A repeat issue is a process problem, not a reporting one, so "
        "these vendors head the follow-up list."
    )
    repeat = aud[aud["repeat_operational_issue"] == "Yes"]
    watch = (
        repeat.groupby(["vendor_id", "process"])
        .size()
        .reset_index(name="repeat_issues")
        .merge(
            inc.groupby("vendor_id")["damage_cost_usd"]
            .sum()
            .reset_index(name="total_cost_usd"),
            on="vendor_id",
        )
        .sort_values("total_cost_usd", ascending=False)
    )
    st.dataframe(watch)
