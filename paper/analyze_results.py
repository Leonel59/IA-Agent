#!/usr/bin/env python3
"""Reproducible statistical analysis script for IA-Agent benchmark (Baseline vs. IA-Agent).

Usage:
    python paper/analyze_results.py --input results/runs.csv --out paper/

Uses only Python's standard library by default so it runs anywhere without setup.
If `scipy` is installed, exact/asymptotic Wilcoxon signed-rank p-values are used.
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REQUIRED_COLUMNS = [
    "task_id",
    "category",
    "model",
    "reasoning_effort",
    "condition",
    "run",
    "input_tokens",
    "output_tokens",
    "turns",
    "wall_time_sec",
    "task_pass",
    "hallucinated_refs",
    "out_of_scope_files",
    "security_violations",
]

CONTINUOUS_METRICS = [
    ("input_tokens", "Input Tokens"),
    ("output_tokens", "Output Tokens"),
    ("turns", "Turns"),
    ("wall_time_sec", "Wall Time (s)"),
    ("hallucinated_refs", "Hallucinated Refs"),
    ("out_of_scope_files", "Out-of-Scope Files"),
    ("security_violations", "Security Violations"),
]


def parse_float(value: str) -> Optional[float]:
    v = (value or "").strip()
    if v == "":
        return None
    return float(v)


def quantile(sorted_vals: List[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    pos = (len(sorted_vals) - 1) * q
    low = math.floor(pos)
    high = math.ceil(pos)
    if low == high:
        return sorted_vals[int(pos)]
    return sorted_vals[low] * (high - pos) + sorted_vals[high] * (pos - low)


def summarize(vals: List[float]) -> Dict[str, float]:
    s = sorted(vals)
    q1 = quantile(s, 0.25)
    q3 = quantile(s, 0.75)
    return {
        "n": float(len(s)),
        "median": statistics.median(s),
        "iqr": q3 - q1,
        "mean": statistics.fmean(s),
        "sd": statistics.stdev(s) if len(s) > 1 else 0.0,
    }


def binomial_two_sided_pvalue(k: int, n: int) -> float:
    """Exact two-sided binomial sign test p-value with p=0.5."""
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)


def paired_test(base_vals: List[float], gov_vals: List[float]) -> Tuple[str, float]:
    """Return (test_name, p_value) for paired differences."""
    diffs = [g - b for b, g in zip(base_vals, gov_vals)]
    nonzero = [d for d in diffs if d != 0]
    if not nonzero:
        return ("Wilcoxon/Sign", 1.0)
    try:
        from scipy.stats import wilcoxon  # type: ignore

        res = wilcoxon(base_vals, gov_vals, zero_method="wilcox")
        return ("Wilcoxon signed-rank", float(res.pvalue))
    except Exception:
        pos = sum(1 for d in nonzero if d > 0)
        return ("Exact sign test", binomial_two_sided_pvalue(pos, len(nonzero)))


def mcnemar_exact(base_bin: List[int], gov_bin: List[int]) -> Tuple[int, int, float]:
    """Return (b_to_fail, b_to_pass, exact_p_value)."""
    fail_to_pass = sum(1 for b, g in zip(base_bin, gov_bin) if b == 0 and g == 1)
    pass_to_fail = sum(1 for b, g in zip(base_bin, gov_bin) if b == 1 and g == 0)
    n = fail_to_pass + pass_to_fail
    return (pass_to_fail, fail_to_pass, binomial_two_sided_pvalue(fail_to_pass, n))


def load_rows(csv_path: Path) -> List[Dict[str, str]]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV file has no header row.")
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required CSV columns: {', '.join(missing)}")
        return [r for r in reader if (r.get("task_id") or "").strip()]


def build_pairs(rows: List[Dict[str, str]]) -> Dict[Tuple[str, str, str, str], Dict[str, Dict[str, str]]]:
    pairs: Dict[Tuple[str, str, str, str], Dict[str, Dict[str, str]]] = defaultdict(dict)
    for r in rows:
        cond = (r.get("condition") or "").strip().lower()
        if cond not in ("baseline", "ia_agent"):
            continue
        key = (
            r["task_id"].strip(),
            r["model"].strip(),
            r["reasoning_effort"].strip(),
            r["run"].strip(),
        )
        pairs[key][cond] = r
    return {k: v for k, v in pairs.items() if "baseline" in v and "ia_agent" in v}


def fmt_pct_change(base_med: float, gov_med: float) -> str:
    if base_med == 0:
        return "n/a" if gov_med == 0 else "+inf"
    delta = ((gov_med - base_med) / base_med) * 100.0
    return f"{delta:+.1f}%"


def generate_reports(csv_path: Path, out_dir: Path) -> None:
    rows = load_rows(csv_path)
    pairs = build_pairs(rows)
    out_dir.mkdir(parents=True, exist_ok=True)

    md_lines = [
        "# Resumen Estadístico — IA-Agent Benchmark",
        "",
        f"- **Archivo fuente:** `{csv_path.as_posix()}`",
        f"- **Filas leídas:** `{len(rows)}`",
        f"- **Pares completos (`baseline` vs. `ia_agent`):** `{len(pairs)}`",
        "",
    ]

    tex_lines = [
        "% Auto-generated by paper/analyze_results.py — do not edit manually.",
        r"\begin{table}[htbp]",
        r"\centering",
        r"\caption{Paired comparison between Baseline and IA-Agent (context-engineered) runs.}",
        r"\label{tab:main-results}",
        r"\begin{tabular}{lcccc}",
        r"\hline",
        r"Metric & Baseline (Med [IQR]) & IA-Agent (Med [IQR]) & $\Delta$ Med & $p$-value \\",
        r"\hline",
    ]

    if not pairs:
        msg = "No hay pares completos con datos numéricos todavía. Llena `results/runs.csv` y vuelve a ejecutar."
        md_lines.append(f"> {msg}")
        tex_lines.append(r"\multicolumn{5}{c}{Pending empirical data in \texttt{results/runs.csv}.} \\")
    else:
        md_lines.extend([
            "| Métrica | N pares | Baseline (Med [IQR]) | IA-Agent (Med [IQR]) | Cambio | Prueba | p-value |",
            "| :--- | ---: | :---: | :---: | :---: | :--- | ---: |",
        ])
        for col, label in CONTINUOUS_METRICS:
            b_vals, g_vals = [], []
            for pair in pairs.values():
                bv = parse_float(pair["baseline"].get(col, ""))
                gv = parse_float(pair["ia_agent"].get(col, ""))
                if bv is not None and gv is not None:
                    b_vals.append(bv)
                    g_vals.append(gv)
            if not b_vals:
                continue
            bs = summarize(b_vals)
            gs = summarize(g_vals)
            tname, pval = paired_test(b_vals, g_vals)
            pct = fmt_pct_change(bs["median"], gs["median"])
            md_lines.append(
                f"| {label} | {len(b_vals)} | {bs['median']:.1f} [{bs['iqr']:.1f}] | "
                f"{gs['median']:.1f} [{gs['iqr']:.1f}] | {pct} | {tname} | {pval:.4g} |"
            )
            tex_lines.append(
                f"{label} & {bs['median']:.1f} [{bs['iqr']:.1f}] & "
                f"{gs['median']:.1f} [{gs['iqr']:.1f}] & {pct.replace('%', r'\%')} & {pval:.4g} \\\\"
            )

        # Binary task_pass (McNemar exact)
        b_bin, g_bin = [], []
        for pair in pairs.values():
            bv = parse_float(pair["baseline"].get("task_pass", ""))
            gv = parse_float(pair["ia_agent"].get("task_pass", ""))
            if bv is not None and gv is not None:
                b_bin.append(1 if bv >= 0.5 else 0)
                g_bin.append(1 if gv >= 0.5 else 0)
        if b_bin:
            p2f, f2p, mp = mcnemar_exact(b_bin, g_bin)
            b_rate = (sum(b_bin) / len(b_bin)) * 100.0
            g_rate = (sum(g_bin) / len(g_bin)) * 100.0
            md_lines.extend([
                "",
                "## Tasa de Éxito (`task_pass`, McNemar exacto)",
                "",
                f"- **Baseline:** `{sum(b_bin)}/{len(b_bin)}` (`{b_rate:.1f}%`)",
                f"- **IA-Agent:** `{sum(g_bin)}/{len(g_bin)}` (`{g_rate:.1f}%`)",
                f"- **Discordantes:** `0→1 = {f2p}`, `1→0 = {p2f}`, `p = {mp:.4g}`",
            ])
            tex_lines.append(
                f"Task Pass Rate (\\%) & {b_rate:.1f}\\% & {g_rate:.1f}\\% & {g_rate - b_rate:+.1f} pp & {mp:.4g} \\\\"
            )

    tex_lines.extend([
        r"\hline",
        r"\end{tabular}",
        r"\end{table}",
    ])

    (out_dir / "summary_report.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    (out_dir / "tables_generated.tex").write_text("\n".join(tex_lines) + "\n", encoding="utf-8")
    print(f"Wrote {(out_dir / 'summary_report.md')} and {(out_dir / 'tables_generated.tex')}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze paired IA-Agent benchmark runs.")
    parser.add_argument("--input", default="results/runs.csv", help="Path to runs CSV file.")
    parser.add_argument("--out", default="paper", help="Output directory for generated reports.")
    args = parser.parse_args()
    generate_reports(Path(args.input), Path(args.out))


if __name__ == "__main__":
    main()
