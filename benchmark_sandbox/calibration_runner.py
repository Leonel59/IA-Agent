#!/usr/bin/env python3
"""Pre-flight isolation validator, counterbalanced schedule builder, and trace scaffolder (Phase 5)."""

from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path
from typing import Dict, List

INSTRUCTION_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    ".cursorrules",
    ".github/copilot-instructions.md",
)
CONDITIONS = ("B0", "B1", "B2", "B3", "B4")


def check_directory_isolation(target_dir: Path) -> List[str]:
    """Return list of leaked instruction files in `target_dir` or any ancestor directory."""
    resolved = target_dir.resolve()
    leaks: List[str] = []
    for folder in (resolved, *resolved.parents):
        for rel in INSTRUCTION_FILES:
            candidate = folder / rel
            if candidate.exists():
                leaks.append(str(candidate))
    return leaks


def build_counterbalanced_schedule(
    task_ids: List[str],
    runs_per_cell: int = 2,
    seed: int = 2026,
) -> List[Dict[str, object]]:
    """Build a deterministic counterbalanced execution schedule for B0-B4."""
    if not task_ids:
        raise ValueError("task_ids must not be empty")
    if runs_per_cell < 1:
        raise ValueError("runs_per_cell must be >= 1")
    rng = random.Random(seed)
    schedule: List[Dict[str, object]] = []
    order = 1
    for run in range(1, runs_per_cell + 1):
        for tid in task_ids:
            conds = list(CONDITIONS)
            rng.shuffle(conds)
            for cond in conds:
                schedule.append({
                    "exec_order": order,
                    "task_id": tid,
                    "condition": cond,
                    "run": run,
                    "trace_bundle_id": f"{tid}_{cond}_r{run}",
                })
                order += 1
    return schedule


def scaffold_trace_bundle(base_dir: Path, bundle_id: str, metadata: Dict[str, object]) -> Path:
    """Create the reproducible trace bundle directory layout specified in VERICONTEXT_PROTOCOL_V2.md."""
    bundle_dir = base_dir / bundle_id
    bundle_dir.mkdir(parents=True, exist_ok=True)
    (bundle_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    for name in ("prompt.txt", "retrieved_sources.json", "diff.patch", "verifier_output.json", "agent_final.md"):
        p = bundle_dir / name
        if not p.exists():
            p.write_text("{}\n" if name.endswith(".json") else "", encoding="utf-8")
    return bundle_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="VeriContext v2.0 Phase 5 calibration helper.")
    parser.add_argument("--check-isolation", help="Directory to audit for leaked ancestor instruction files.")
    parser.add_argument("--emit-schedule", help="Optional CSV output path for calibration schedule.")
    parser.add_argument("--runs", type=int, default=2)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()

    if args.check_isolation:
        leaks = check_directory_isolation(Path(args.check_isolation))
        print(json.dumps({"isolated": len(leaks) == 0, "leaks": leaks}, indent=2))
        if leaks:
            raise SystemExit(1)

    if args.emit_schedule:
        # Stratified 6-task calibration pilot (1 per family T1-T6)
        tasks = ["T1-01", "T2-02", "T3-01", "T4-01", "T5-01", "T6-01"]
        sched = build_counterbalanced_schedule(tasks, runs_per_cell=args.runs, seed=args.seed)
        out = Path(args.emit_schedule)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(sched[0].keys()))
            writer.writeheader()
            writer.writerows(sched)
        print(f"Wrote {len(sched)} scheduled cells to {out}")


if __name__ == "__main__":
    main()
