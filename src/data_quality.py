"""Data quality checks for the incident and cost tables.

Added 2026-12-05: run before the pipeline so bad rows fail loudly instead
of silently skewing the exposure numbers. Checks: missing costs,
negative costs, orphan cost rows with no incident, duplicate incident
ids. All inputs are SYNTHETIC.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_checks():
    inc = list(csv.DictReader(open(ROOT / "data/incidents.csv")))
    costs = list(csv.DictReader(open(ROOT / "data/damage_costs.csv")))
    issues = []
    ids = set()
    for r in inc:
        if r["incident_id"] in ids:
            issues.append(f"duplicate incident_id {r['incident_id']}")
        ids.add(r["incident_id"])
        try:
            c = float(r["damage_cost_usd"])
        except (TypeError, ValueError):
            issues.append(f"missing cost {r['incident_id']}")
            continue
        if c < 0:
            issues.append(f"negative cost {r['incident_id']}")
    for c in costs:
        if c["incident_id"] not in ids:
            issues.append(f"orphan cost row {c['incident_id']}")
        parts = float(c["parts_usd"]) + float(c["labour_usd"]) + float(c["downtime_usd"])
        if abs(parts - float(c["total_usd"])) > 0.01:
            issues.append(f"cost components do not sum {c['incident_id']}")
    return issues


if __name__ == "__main__":
    found = run_checks()
    print(f"{len(found)} data quality issues" if found else "all data quality checks passed")
    for i in found:
        print(" -", i)
