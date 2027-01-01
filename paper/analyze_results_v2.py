#!/usr/bin/env python3
"""VeriContext v2.0 statistical analysis pipeline (fixes A-01..A-08 from Phase 0 audit).

Key improvements over v1.0 analyze_results.py:
  - A-01: Supports B0-B4 ablation contrasts (consecutive + B0 vs B4).
  - A-02: Logs skipped/incomplete rows explicitly (zero silent discrepancy).
  - A-03: Stratifies by (environment, model, reasoning_effort) so heterogeneous rounds are never pooled.
  - A-04: Computes Cliff's delta effect size, Cohen's g (McNemar), and bootstrap 95% CIs.
  - A-05: Applies Holm-Bonferroni multiple-comparison correction (`p_adj`).
  - A-06: Distinguishes zero-variance ceiling effect from statistical equivalence.
  - A-07: Computes normalized efficiency (`tokens_per_success`, `cost_per_success`) and run variance.
  - A-08: Clean separation of `contract_violations` vs `security_regressions`.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

CONDITIONS = ("B0", "B1", "B2", "B3", "B4")
CONTRASTS: List[Tuple[str, str]] = [
    ("B0", "B1"),
    ("B1", "B2"),
    ("B2", "B3"),
    ("B3", "B4"),
    ("B0", "B4"),
]

CONTINUOUS_METRICS = [
    ("input_tokens", "Input Tokens"),
    ("output_tokens", "Output Tokens"),
    ("turns", "Turns"),
    ("wall_time_sec", "Wall Time (s)"),
    ("cost_usd", "Cost (USD)"),
    ("contract_violations", "Contract Violations"),
    ("security_regressions", "Security Regressions"),
    ("out_of_scope_files", "Out-of-Scope Files"),
    ("hallucinated_refs", "Hallucinated Refs"),
    ("evidence_completeness", "Evidence Completeness"),
]


def parse_float(value: str) -> Optional[float]:
    v = (value or "").strip()
    if v == "":
        return None
    return float(v)


def cliffs_delta(x: Sequence[float], y: Sequence[float]) -> float:
    """Compute Cliff's delta in [-1, 1] for y vs x (positive => y > x)."""
    if not x or not y:
        return 0.0
    gt = sum(1 for yi in y for xi in x if yi > xi)
    lt = sum(1 for yi in y for xi in x if yi < xi)
    return (gt - lt) / (len(x) * len(y))


def bootstrap_median_diff_ci(
    a_vals: Sequence[float],
    b_vals: Sequence[float],
    n_boot: int = 1000,
    seed: int = 42,
) -> Tuple[float, float]:
    """Deterministic paired bootstrap 95% CI for median(b - a)."""
    diffs = [b - a for a, b in zip(a_vals, b_vals)]
    if not diffs:
        return (0.0, 0.0)
    rng = random.Random(seed)
    n = len(diffs)
    boots = sorted(statistics.median(rng.choices(diffs, k=n)) for _ in range(n_boot))
    lo_idx = int(0.025 * (n_boot - 1))
    hi_idx = int(0.975 * (n_boot - 1))
    return (boots[lo_idx], boots[hi_idx])


def binomial_two_sided_pvalue(k: int, n: int) -> float:
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)


def paired_test(a_vals: Sequence[float], b_vals: Sequence[float]) -> Tuple[str, float, str]:
    """Return (test_name, raw_p_value, power_note)."""
    diffs = [b - a for a, b in zip(a_vals, b_vals)]
    nonzero = [d for d in diffs if d != 0]
    if not nonzero:
        return ("Exact sign test", 1.0, "zero_var_no_power")
    try:
        from scipy.stats import wilcoxon  # type: ignore

        res = wilcoxon(a_vals, b_vals, zero_method="wilcox")
        return ("Wilcoxon signed-rank", float(res.pvalue), "ok")
    except Exception:
        pos = sum(1 for d in nonzero if d > 0)
        return ("Exact sign test", binomial_two_sided_pvalue(pos, len(nonzero)), "ok")


def mcnemar_exact(a_bin: Sequence[int], b_bin: Sequence[int]) -> Tuple[int, int, float, float]:
    """Return (a1_b0, a0_b1, exact_p_value, cohens_g)."""
    a0_b1 = sum(1 for a, b in zip(a_bin, b_bin) if a == 0 and b == 1)
    a1_b0 = sum(1 for a, b in zip(a_bin, b_bin) if a == 1 and b == 0)
    n = a0_b1 + a1_b0
    if n == 0:
        return (0, 0, 1.0, 0.0)
    cohens_g = (a0_b1 / n) - 0.5
    return (a1_b0, a0_b1, binomial_two_sided_pvalue(a0_b1, n), cohens_g)


def holm_bonferroni(pvals: Sequence[float]) -> List[float]:
    """Return Holm-Bonferroni adjusted p-values in original order."""
    m = len(pvals)
    if m == 0:
        return []
    indexed = sorted(enumerate(pvals), key=lambda x: x[1])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p) in enumerate(indexed):
        adj = min(1.0, (m - rank) * p)
        running_max = max(running_max, adj)
        adjusted[orig_idx] = running_max
    return adjusted


def efficiency_ratios(rows: Sequence[Dict[str, str]]) -> Dict[str, Optional[float]]:
    """Compute tokens_per_success and cost_per_success over rows with valid task_pass."""
    total_tokens = 0.0
    total_cost = 0.0
    has_tokens = False
    has_cost = False
    successes = 0
    for r in rows:
        tp = parse_float(r.get("task_pass", ""))
        if tp is not None and tp >= 0.5:
            successes += 1
        it = parse_float(r.get("input_tokens", ""))
        ot = parse_float(r.get("output_tokens", ""))
        if it is not None and ot is not None:
            total_tokens += it + ot
            has_tokens = True
        cu = parse_float(r.get("cost_usd", ""))
        if cu is not None:
            total_cost += cu
            has_cost = True
    if successes == 0:
        return {"tokens_per_success": None, "cost_per_success": None, "successes": 0.0}
    return {
        "tokens_per_success": (total_tokens / successes) if has_tokens else None,
        "cost_per_success": (total_cost / successes) if has_cost else None,
        "successes": float(successes),
    }


def load_v2_rows(csv_path: Path) -> Tuple[List[Dict[str, str]], List[str]]:
    """Load rows and return (valid_rows, skipped_reasons)."""
    skipped: List[str] = []
    valid: List[Dict[str, str]] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for i, r in enumerate(reader, start=2):
            tid = (r.get("task_id") or "").strip()
            cond = (r.get("condition") or "").strip().upper()
            if not tid or cond not in CONDITIONS:
                skipped.append(f"line {i}: invalid task_id/condition ({tid}/{cond})")
                continue
            if parse_float(r.get("task_pass", "")) is None:
                skipped.append(f"line {i}: missing task_pass ({tid}/{cond})")
                continue
            r["condition"] = cond
            valid.append(r)
    return valid, skipped


def analyze_csv(csv_path: Path) -> Dict[str, object]:
    """Run stratified B0-B4 analysis and return structured dictionary."""
    rows, skipped = load_v2_rows(csv_path)
    strata: Dict[Tuple[str, str, str], Dict[Tuple[str, str], Dict[str, Dict[str, str]]]] = defaultdict(
        lambda: defaultdict(dict)
    )
    for r in rows:
        stratum = (
            (r.get("environment") or "").strip(),
            (r.get("model") or "").strip(),
            (r.get("reasoning_effort") or "").strip(),
        )
        pair_key = ((r.get("task_id") or "").strip(), (r.get("run") or "").strip())
        strata[stratum][pair_key][r["condition"]] = r

    results_by_stratum: Dict[str, List[Dict[str, object]]] = {}
    for stratum, pair_map in sorted(strata.items()):
        s_label = " | ".join(stratum)
        records: List[Dict[str, object]] = []
        raw_pvals: List[float] = []
        for cond_a, cond_b in CONTRASTS:
            matched = [v for v in pair_map.values() if cond_a in v and cond_b in v]
            if not matched:
                continue
            # Binary task_pass
            a_bin = [1 if (parse_float(m[cond_a]["task_pass"]) or 0) >= 0.5 else 0 for m in matched]
            b_bin = [1 if (parse_float(m[cond_b]["task_pass"]) or 0) >= 0.5 else 0 for m in matched]
            a1b0, a0b1, mp, g = mcnemar_exact(a_bin, b_bin)
            raw_pvals.append(mp)
            records.append({
                "contrast": f"{cond_a} vs {cond_b}",
                "metric": "task_pass",
                "n_pairs": len(matched),
                "a_summary": f"{sum(a_bin)}/{len(a_bin)}",
                "b_summary": f"{sum(b_bin)}/{len(b_bin)}",
                "effect_size": round(g, 4),
                "ci95": None,
                "p_raw": mp,
                "test": "McNemar exact",
                "power_note": "zero_var_no_power" if (a1b0 + a0b1 == 0) else "ok",
            })
            for col, label in CONTINUOUS_METRICS:
                a_vals, b_vals = [], []
                for m in matched:
                    av = parse_float(m[cond_a].get(col, ""))
                    bv = parse_float(m[cond_b].get(col, ""))
                    if av is not None and bv is not None:
                        a_vals.append(av)
                        b_vals.append(bv)
                if not a_vals:
                    continue
                tname, pval, pnote = paired_test(a_vals, b_vals)
                delta = cliffs_delta(a_vals, b_vals)
                ci = bootstrap_median_diff_ci(a_vals, b_vals)
                raw_pvals.append(pval)
                records.append({
                    "contrast": f"{cond_a} vs {cond_b}",
                    "metric": col,
                    "label": label,
                    "n_pairs": len(a_vals),
                    "a_summary": f"{statistics.median(a_vals):.2f}",
                    "b_summary": f"{statistics.median(b_vals):.2f}",
                    "effect_size": round(delta, 4),
                    "ci95": (round(ci[0], 4), round(ci[1], 4)),
                    "p_raw": pval,
                    "test": tname,
                    "power_note": pnote,
                })
        adj = holm_bonferroni(raw_pvals)
        for rec, padj in zip(records, adj):
            rec["p_adj_holm"] = padj
        results_by_stratum[s_label] = records

    eff_by_cond = {
        c: efficiency_ratios([r for r in rows if r["condition"] == c]) for c in CONDITIONS
    }
    return {
        "valid_rows": len(rows),
        "skipped_rows": skipped,
        "strata": results_by_stratum,
        "efficiency": eff_by_cond,
    }


def write_markdown_report(summary: Dict[str, object], out_path: Path) -> None:
    lines = [
        "# VeriContext v2.0 Statistical Summary",
        "",
        f"- **Valid rows:** `{summary['valid_rows']}`",
        f"- **Skipped/incomplete rows:** `{len(summary['skipped_rows'])}`",
    ]
    for msg in summary["skipped_rows"]:
        lines.append(f"  - {msg}")
    lines.append("")
    for stratum, recs in summary["strata"].items():
        lines.extend([
            f"## Stratum: `{stratum}`",
            "",
            "| Contrast | Metric | N | Med/Rate A | Med/Rate B | Effect | 95% CI | p_raw | p_adj (Holm) | Note |",
            "| :--- | :--- | ---: | :---: | :---: | ---: | :---: | ---: | ---: | :--- |",
        ])
        for r in recs:
            ci_s = f"[{r['ci95'][0]}, {r['ci95'][1]}]" if r["ci95"] else "n/a"
            lines.append(
                f"| {r['contrast']} | {r['metric']} | {r['n_pairs']} | {r['a_summary']} | {r['b_summary']} | "
                f"{r['effect_size']:.3f} | {ci_s} | {r['p_raw']:.4g} | {r['p_adj_holm']:.4g} | {r['power_note']} |"
            )
        lines.append("")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze VeriContext v2.0 B0-B4 runs.")
    parser.add_argument("--input", required=True, help="Path to runs_v2.csv")
    parser.add_argument("--out", default="paper/summary_report_v2.md", help="Output markdown report path.")
    args = parser.parse_args()
    summary = analyze_csv(Path(args.input))
    write_markdown_report(summary, Path(args.out))
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
