# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)
"""Check Study A from the paired counts in README.md. Python 3.10+, standard library."""
from collections import Counter
from pathlib import Path
import csv


def check(rows):
    totals = [0, 0, 0]
    differences = Counter()
    for f1, f5, h3, images in rows:
        for i, hits in enumerate((f1, f5, h3)):
            if not 0 <= hits <= 3 or images <= 0:
                raise ValueError("Invalid correct count or image frequency")
            totals[i] += hits * images
        differences[h3 - f5] += images
    n = sum(differences.values())
    if n != 360 or totals != [1011, 1061, 1059]:
        raise ValueError("Counts disagree with Study A")
    scale = 100 / (3 * n)
    for arm, hits in zip(("F1", "F5", "H3"), totals):
        print(f"{arm}: {hits}/{3*n} = {hits*scale:.2f}%")
    print(f"H3 minus F5: {(totals[2]-totals[1])*scale:+.3f} percentage points")

    # Count all ordered samples with replacement, using integer multiplicities.
    mass = {0: 1}
    for _ in range(n):
        updated = Counter()
        for current, count in mass.items():
            for delta, frequency in differences.items():
                updated[current + delta] += count * frequency
        mass = updated

    def percentile(k):
        cumulative = 0
        for delta in sorted(mass):
            cumulative += mass[delta]
            if cumulative * 40 >= k * n**n:
                return delta * scale
        raise ArithmeticError("Incomplete bootstrap distribution")

    print(f"Full paired bootstrap 95% interval: [{percentile(1):+.3f}, "
          f"{percentile(39):+.3f}] percentage points")


if __name__ == "__main__":
    with Path(__file__).with_name("paired_counts.csv").open(encoding="ascii") as f:
        reader = csv.reader(f)
        if next(reader) != ["F1", "F5", "H3", "images"]:
            raise ValueError("Unexpected column order")
        check([tuple(map(int, row)) for row in reader])
