# Security Policy

## Scope

This repository hosts **VeriContext** — documentation, an interactive web showcase (`index.html`), synthetic benchmark fixtures (`benchmark_sandbox/`), verification scripts (`verify_v2.py`), statistical analysis tools (`analyze_results_v2.py`), and anonymized research artifacts.

This repository **does not** contain production institutional source code, credentials, API keys, private URLs, database dumps, or personal data.

## Supported Versions

| Track | Status | Security Fixes |
| :--- | :--- | :---: |
| **VeriContext v2.0** (`verify_v2.py`, `analyze_results_v2.py`, `tests/`) | Active | Yes |
| **IA-Agent v1.0** (frozen historical baseline) | Archived (read-only) | No (preserved for reproducibility) |

## Reporting a Vulnerability

If you discover a security issue in this repository (e.g., unsafe script behavior, XSS in `index.html`, accidental exposure of sensitive data, or a bypass in `verify_v2.py`):

1. **Do not** disclose exploit details in a public issue before triage.
2. Open a **GitHub Security Advisory** via the repository's *Security* tab (preferred), or contact the maintainer at `luisleonel596@gmail.com`.
3. Include: affected file/line, steps to reproduce, expected vs. actual behavior, and potential impact.

We aim to acknowledge reports within **72 hours** and provide a fix or documented mitigation as quickly as possible.

## Benchmark Security Standards

- Synthetic vulnerabilities inside `benchmark_sandbox/src/` (e.g., unvalidated endpoints, dynamic SQL examples, missing RBAC checks) exist **strictly for reproducible evaluation** inside isolated sandboxes.
- Never deploy `benchmark_sandbox/` code into production environments.
- When reporting benchmark issues, distinguish **fail-open security regressions** (`security_regressions`) from **fail-closed contract mismatches** (`contract_violations`).
