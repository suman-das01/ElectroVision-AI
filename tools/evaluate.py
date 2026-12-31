import csv
import sys
from collections import Counter


def score(rows):
    totals, hits = Counter(), Counter()
    for row in rows:
        expected = (row.get("expected") or "").strip().casefold()
        actual = (row.get("predicted") or "").strip().casefold()
        if not expected or not actual:
            raise ValueError("Provide expected and predicted columns for every image")
        totals[expected] += 1
        hits[expected] += int(expected == actual)
    return {key: (hits[key], totals[key]) for key in sorted(totals)}


if __name__ == "__main__":
    # python tools/evaluate.py results.csv
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
        for label, (hits, count) in score(csv.DictReader(source)).items():
            print(f"{label}: {hits}/{count} ({hits/count:.1%})")
