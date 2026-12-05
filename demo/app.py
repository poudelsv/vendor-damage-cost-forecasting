"""Vendor Damage Cost Forecasting - Streamlit demo.

Run guide (from the repo root):
    pip install -r demo/requirements.txt
    streamlit run demo/app.py

Pages live in demo/pages/*.py. Each page module exposes TITLE (str) and
render(ctx), where ctx is a dict of DataFrames loaded from data/*.csv.
Pages are discovered at runtime, so adding a page is just adding a file.

All figures are computed from the CSVs at render time. The only fixed
numbers are documented model constants (the 2-per-month incident
baseline and the 25% achievable-reduction assumption - see
demo/pages/04_cost_model.py). All data is SYNTHETIC sample data, not
real Delta records.
"""

from pathlib import Path
import importlib.util

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
PAGES_DIR = Path(__file__).resolve().parent / "pages"


@st.cache_data
def load_data():
    """Load the sample CSVs. Cached so page switches do not re-read disk."""
    data = ROOT / "data"
    return {
        "incidents": pd.read_csv(data / "incidents.csv", parse_dates=["incident_date"]),
        "audits": pd.read_csv(data / "audits.csv", parse_dates=["audit_date"]),
        "damage_costs": pd.read_csv(data / "damage_costs.csv"),
        "vendors": pd.read_csv(data / "vendors.csv"),
    }


def discover_pages():
    """Find demo/pages/*.py modules and return [(TITLE, render), ...]."""
    pages = []
    for path in sorted(PAGES_DIR.glob("*.py")):
        if path.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        pages.append((module.TITLE, module.render))
    return pages


def main():
    st.set_page_config(page_title="Vendor Damage Cost Forecasting", layout="wide")
    st.sidebar.title("Vendor Damage Cost Forecasting")
    st.sidebar.caption("Synthetic sample data only - not real Delta records.")
    ctx = load_data()
    pages = discover_pages()
    titles = [title for title, _ in pages]
    choice = st.sidebar.selectbox("Page", titles)
    render = dict(pages)[choice]
    render(ctx)


if __name__ == "__main__":
    main()
