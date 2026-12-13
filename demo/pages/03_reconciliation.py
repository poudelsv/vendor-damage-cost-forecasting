"""Audit reconciliation: vendor submissions vs safety-leader audits."""

import streamlit as st

TITLE = "Reconciliation"


def render(ctx):
    aud = ctx["audits"]
    st.title("Audit Reconciliation")
    st.write(
        "Each audit compares what the vendor reported with what the Delta "
        "safety leader found. A discrepancy is a reporting gap; a repeat "
        "operational issue is a process problem."
    )
    n_audits = len(aud)
    discrepant = aud[aud["discrepancy_type"] != "match"]
    repeat = aud[aud["repeat_operational_issue"] == "Yes"]
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Audits", f"{n_audits}")
    col2.metric("Discrepant audits", f"{len(discrepant)}")
    col3.metric("Discrepancy rate", f"{100 * len(discrepant) / max(1, n_audits):.1f}%")
    col4.metric("Repeat operational issues", f"{len(repeat)}")

    st.subheader("Discrepancies by type")
    by_type = aud["discrepancy_type"].value_counts().reset_index()
    by_type.columns = ["discrepancy_type", "audits"]
    st.bar_chart(by_type.set_index("discrepancy_type")["audits"])
    st.dataframe(by_type)

    st.subheader("Discrepancies by vendor and process")
    by_vendor = (
        discrepant.groupby(["vendor_id", "process"])
        .size()
        .reset_index(name="discrepant_audits")
        .sort_values("discrepant_audits", ascending=False)
    )
    st.dataframe(by_vendor)

    st.subheader("Discrepant audit rows")
    st.dataframe(
        discrepant[
            [
                "audit_id",
                "audit_date",
                "vendor_id",
                "process",
                "vendor_reported_findings",
                "leader_findings",
                "discrepancy_type",
                "repeat_operational_issue",
            ]
        ]
    )
