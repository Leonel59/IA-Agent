# Contributing to VeriContext

Thank you for your interest in contributing to **VeriContext** (*Verifiable Context Governance for AI Coding Agents*).

## Core Integrity Rules

1. **Preserve the v1.0 historical baseline:** Do **not** edit, delete, or rewrite frozen v1.0 files (`results/runs.csv`, `paper/summary_report.md`, `CONTEXT_SYSTEMATIZATION.md`, `RESEARCH_PROTOCOL.md`, `paper/TASK_BANK.md`, `benchmark_sandbox/verify.py`, `paper/analyze_results.py`). Their SHA-256 checksums are verified automatically by `tests/test_vericontext_v2.py`.
2. **Never commit proprietary data or secrets:** All benchmark fixtures, logs, and task descriptions must be synthetic or strictly anonymized.
3. **Separate motivation from validated claims:** Avoid stating superiority, scale, or significance without reproducible evidence from the `B0–B4` protocol.
4. **Report null, negative, and mixed results honestly:** Failed runs and limitations are first-class scientific findings.

## Local Verification

Run the automated test suite before opening a Pull Request:

```bash
py -m unittest discover -s tests -v
```

*(On Linux/macOS use `python3 -m unittest discover -s tests -v`.)*

## Adding or Improving a Task, Check, or Fix

1. Fork or branch from `main` using a descriptive branch name (e.g., `feat/t6-fixture`, `fix/verifier-regex`).
2. Add unit tests in `tests/` covering both **positive** and **negative/edge** cases (e.g., comments, *fail-closed* vs. *fail-open* behavior).
3. Use [Conventional Commits](https://www.conventionalcommits.org/):
   - `feat(scope): ...`
   - `fix(scope): ...`
   - `docs(scope): ...`
   - `test(scope): ...`
   - `refactor(scope): ...`
4. Keep diffs minimal and aligned with the scope of your change.

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](./LICENSE).
