#!/usr/bin/env python3
"""Inter-rater reliability calculator (Cohen's kappa) for VeriContext Phase 7 taxonomy validation.

Stdlib-only implementation supporting:
  - Nominal/binary paired annotations from two blinded raters.
  - Observed agreement (Po), chance agreement (Pe), Cohen's kappa, SE, 95% CI.
  - Safe handling of degenerate Pe == 1.0 (unanimous single-category ratings).
  - Confusion matrix and Landis-Koch agreement band interpretation.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


def landis_koch_band(kappa: float) -> str:
    if kappa < 0:
        return "poor"
    if kappa < 0.21:
        return "slight"
    if kappa < 0.41:
        return "fair"
    if kappa < 0.61:
        return "moderate"
    if kappa < 0.81:
        return "substantial"
    return "almost_perfect"


def cohens_kappa(rater_a: Sequence[str], rater_b: Sequence[str]) -> Dict[str, object]:
    """Compute Cohen's kappa and diagnostics for two equal-length nominal rating sequences."""
    if len(rater_a) != len(rater_b):
        raise ValueError("rater_a and rater_b must have equal length")
    n = len(rater_a)
    if n == 0:
        raise ValueError("ratings must not be empty")

    labels = sorted(set(rater_a) | set(rater_b))
    counts_a = Counter(rater_a)
    counts_b = Counter(rater_b)
    agree = sum(1 for a, b in zip(rater_a, rater_b) if a == b)
    po = agree / n
    pe = sum((counts_a[lbl] / n) * (counts_b[lbl] / n) for lbl in labels)

    matrix: Dict[str, Dict[str, int]] = {la: {lb: 0 for lb in labels} for la in labels}
    for a, b in zip(rater_a, rater_b):
        matrix[a][b] += 1

    if math.isclose(1.0 - pe, 0.0):
        # Degenerate case: both raters assigned the exact same single category to every item.
        kappa = 1.0 if math.isclose(po, 1.0) else 0.0
        se = 0.0
        ci95 = (kappa, kappa)
        note = "degenerate_pe_eq_1"
    else:
        kappa = (po - pe) / (1.0 - pe)
        se = math.sqrt(max(0.0, (po * (1.0 - po)) / (n * ((1.0 - pe) ** 2))))
        lo = max(-1.0, kappa - 1.96 * se)
        hi = min(1.0, kappa + 1.96 * se)
        ci95 = (round(lo, 4), round(hi, 4))
        note = "ok"

    return {
        "n": n,
        "labels": labels,
        "po": round(po, 4),
        "pe": round(pe, 4),
        "kappa": round(kappa, 4),
        "se": round(se, 4),
        "ci95": ci95,
        "band": landis_koch_band(kappa),
        "note": note,
        "confusion_matrix": matrix,
    }


def evaluate_csv(csv_path: Path, col_a: str = "rater_a", col_b: str = "rater_b") -> Dict[str, object]:
    """Compute overall Cohen's kappa from a two-rater CSV file."""
    ra: List[str] = []
    rb: List[str] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            a = (row.get(col_a) or "").strip()
            b = (row.get(col_b) or "").strip()
            if a and b:
                ra.append(a)
                rb.append(b)
    return cohens_kappa(ra, rb)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute Cohen's kappa for blinded MF taxonomy ratings.")
    parser.add_argument("--input", required=True, help="CSV with rater_a and rater_b columns.")
    parser.add_argument("--col-a", default="rater_a")
    parser.add_argument("--col-b", default="rater_b")
    args = parser.parse_args()
    print(json.dumps(evaluate_csv(Path(args.input), args.col_a, args.col_b), indent=2))


if __name__ == "__main__":
    main()
