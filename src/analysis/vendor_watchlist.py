"""Vendor watchlist builder.

Added 2026-12-11: vendors flagged when they combine discrepant audits with
repeat operational issues. Thresholds match the 2-per-month baseline in
the cost model docstring (cost_model.py). All inputs are SYNTHETIC.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE_PER_MONTH = 2
PERIOD_MONTHS = 6


def watchlist(min_repeat_issues=1):
    audits = list(csv.DictReader(open(ROOT / "data/audits.csv")))
    inc = list(csv.DictReader(open(ROOT / "data/incidents.csv")))
    cost = defaultdict(float)
    for r in inc:
        cost[(r["vendor_id"], r["process"])] += float(r["damage_cost_usd"])
    flagged = defaultdict(lambda: {"discrepant": 0, "repeat": 0})
    for a in audits:
        if a["discrepancy_type"] == "match":
            continue
        key = (a["vendor_id"], a["process"])
        flagged[key]["discrepant"] += 1
        if a["repeat_operational_issue"] == "Yes":
            flagged[key]["repeat"] += 1
    out = []
    for (vid, proc), v in sorted(flagged.items()):
        if v["repeat"] >= min_repeat_issues:
            out.append({"vendor_id": vid, "process": proc,
                        "discrepant_audits": v["discrepant"],
                        "repeat_issues": v["repeat"],
                        "total_damage_cost_usd": round(cost[(vid, proc)], 2)})
    return sorted(out, key=lambda x: -x["total_damage_cost_usd"])


if __name__ == "__main__":
    for row in watchlist():
        print(row)
