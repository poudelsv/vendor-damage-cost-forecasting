"""Severity mix by process.

Added 2026-12-07: a process can look cheap on average while carrying a
long tail of Severe incidents. This splits each process by severity so
the scorecard shows the tail, not just the mean. All inputs SYNTHETIC.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def severity_mix():
    rows = list(csv.DictReader(open(ROOT / "data/incidents.csv")))
    mix = defaultdict(lambda: defaultdict(int))
    for r in rows:
        mix[r["process"]][r["severity"]] += 1
    return [{"process": p, "total": sum(v.values()), **dict(v)}
            for p, v in sorted(mix.items())]


if __name__ == "__main__":
    for row in severity_mix():
        print(row)
