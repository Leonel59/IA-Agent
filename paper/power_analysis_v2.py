#!/usr/bin/env python3
"""Deterministic statistical power and sample-size calculator for VeriContext v2.0.

Stdlib-only implementation supporting:
  - Paired binary outcomes (McNemar normal approx / discordant pairs planning).
  - Paired continuous outcomes (Cohen's dz for tokens, latency, cost, violations).
  - Holm-Bonferroni conservative planning (alpha_adj = alpha / n_contrasts).
  - Ceiling-effect detection on pilot metrics (e.g., baseline >= 95% or zero variance).
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import NormalDist
from typing import Dict, List

STD_NORM = NormalDist(0.0, 1.0)


def z_value(prob: float) -> float:
    return STD_NORM.inv_cdf(prob)


def mcnemar_sample_size(
    p_discordant: float,
    odds_ratio: float,
    alpha: float = 0.05,
    power: float = 0.80,
) -> int:
    """Required number of paired observations for two-sided McNemar test.

    Args:
        p_discordant: Total proportion of discordant pairs (p01 + p10), in (0, 1].
        odds_ratio: Expected ratio p01 / p10 (> 1 or < 1, must != 1).
        alpha: Two-sided Type I error rate.
        power: Desired statistical power (1 - beta).
    """
    if not (0.0 < p_discordant <= 1.0):
        raise ValueError("p_discordant must be in (0, 1]")
    if odds_ratio <= 0 or math.isclose(odds_ratio, 1.0):
        raise ValueError("odds_ratio must be > 0 and != 1")
    p10 = p_discordant / (1.0 + odds_ratio)
    p01 = p_discordant - p10
    z_a = z_value(1.0 - alpha / 2.0)
    z_b = z_value(power)
    # Standard Connor (1987) / Lachin paired proportions formula
    num = (z_a * math.sqrt(p01 + p10) + z_b * math.sqrt((p01 + p10) - (p01 - p10) ** 2)) ** 2
    den = (p01 - p10) ** 2
    return math.ceil(num / den)


def paired_continuous_sample_size(
    dz: float,
    alpha: float = 0.05,
    power: float = 0.80,
) -> int:
    """Required number of pairs for two-sided paired continuous test given Cohen's dz."""
    if dz <= 0:
        raise ValueError("dz must be > 0")
    z_a = z_value(1.0 - alpha / 2.0)
    z_b = z_value(power)
    # + t-distribution finite-sample adjustment (+2 pairs conservative floor)
    n = ((z_a + z_b) / dz) ** 2
    return max(3, math.ceil(n) + 2)


def detect_ceiling_effect(
    baseline_pass: int,
    total_pairs: int,
    threshold: float = 0.95,
) -> Dict[str, object]:
    """Flag potential ceiling effect when baseline task_pass rate meets or exceeds threshold."""
    if total_pairs <= 0:
        raise ValueError("total_pairs must be > 0")
    rate = baseline_pass / total_pairs
    is_ceiling = rate >= threshold
    return {
        "baseline_pass": baseline_pass,
        "total_pairs": total_pairs,
        "baseline_rate": round(rate, 4),
        "threshold": threshold,
        "ceiling_effect_detected": is_ceiling,
        "recommendation": (
            "Increase task complexity/ambiguity (e.g., T3/T4/T6) and rely on continuous metrics "
            "(tokens, latency, contract_violations)."
            if is_ceiling
            else "Pass rate has adequate headroom for binary comparison."
        ),
    }


def build_planning_table(alpha: float = 0.05, power: float = 0.80, n_contrasts: int = 5) -> List[Dict[str, object]]:
    """Generate reference sample-size grid for both unadjusted alpha and Holm-adjusted alpha/m."""
    alpha_adj = alpha / n_contrasts
    rows: List[Dict[str, object]] = []
    for dz in (0.30, 0.50, 0.80):
        rows.append({
            "type": "paired_continuous",
            "effect_label": f"dz={dz:.2f}",
            "alpha_unadj": alpha,
            "n_unadj": paired_continuous_sample_size(dz, alpha=alpha, power=power),
            "alpha_holm": round(alpha_adj, 4),
            "n_holm": paired_continuous_sample_size(dz, alpha=alpha_adj, power=power),
            "power": power,
        })
    for p_disc, or_val in ((0.20, 3.0), (0.30, 3.0), (0.30, 5.0)):
        rows.append({
            "type": "mcnemar_binary",
            "effect_label": f"p_disc={p_disc:.2f}, OR={or_val:.1f}",
            "alpha_unadj": alpha,
            "n_unadj": mcnemar_sample_size(p_disc, or_val, alpha=alpha, power=power),
            "alpha_holm": round(alpha_adj, 4),
            "n_holm": mcnemar_sample_size(p_disc, or_val, alpha=alpha_adj, power=power),
            "power": power,
        })
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="VeriContext v2.0 power and ceiling-effect calculator.")
    parser.add_argument("--baseline-pass", type=int, default=12)
    parser.add_argument("--total-pairs", type=int, default=12)
    parser.add_argument("--alpha", type=float, default=0.05)
    parser.add_argument("--power", type=float, default=0.80)
    parser.add_argument("--contrasts", type=int, default=5)
    args = parser.parse_args()

    payload = {
        "v1_ceiling_check": detect_ceiling_effect(args.baseline_pass, args.total_pairs),
        "planning_grid": build_planning_table(alpha=args.alpha, power=args.power, n_contrasts=args.contrasts),
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
