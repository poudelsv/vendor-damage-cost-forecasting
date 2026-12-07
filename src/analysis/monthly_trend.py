"""Monthly damage trend with rolling average.

Added 2026-12-07: same numbers as sql/monthly_exposure_trend.sql, as a
reusable Python module for the report generator. Reads the local CSVs;
all inputs are SYNTHETIC.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def monthly_trend(window=3):
    rows = list(csv.DictReader(open(ROOT / "data/incidents.csv")))
    by_month = defaultdict(lambda: [0, 0.0])
    for r in rows:
        by_month[r["incident_date"][:7]][0] += 1
        by_month[r["incident_date"][:7]][1] += float(r["damage_cost_usd"])
    months = sorted(by_month)
    out = []
    for i, m in enumerate(months):
        costs = [by_month[x][1] for x in months[max(0, i - window + 1):i + 1]]
        out.append({"month": m, "incidents": by_month[m][0],
                    "total_cost_usd": round(by_month[m][1], 2),
                    "rolling_avg_cost_usd": round(sum(costs) / len(costs), 2)})
    return out


if __name__ == "__main__":
    for row in monthly_trend():
        print(row)
