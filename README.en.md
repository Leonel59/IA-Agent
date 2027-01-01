<div align="center">

**Languages:** [Español](./README.md) · **English**

# VeriContext

**Verifiable Context Governance for AI Coding Agents**

*A scientific framework and experimental protocol to govern, retrieve, constrain, and verify the context used by coding agents in complex software maintenance.*

[![License: MIT](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](./LICENSE)
[![DOI v1.0.1](https://img.shields.io/badge/Zenodo_v1.0.1-10.5281%2Fzenodo.25423271-2563eb?style=flat-square)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Site-GitHub_Pages-10b981?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Framework](https://img.shields.io/badge/Framework-VeriContext_v2.0-7c3aed?style=flat-square)](./VERICONTEXT_FRAMEWORK.md)
[![Protocol](https://img.shields.io/badge/Protocol-Ablation_B0--B4-f59e0b?style=flat-square)](./VERICONTEXT_PROTOCOL_V2.md)
[![Tests](https://img.shields.io/badge/Unit_Tests-14%2F14_PASS-22c55e?style=flat-square)](./tests/test_vericontext_v2.py)

[Interactive Site](https://leonel59.github.io/IA-Agent/) · [Framework v2.0](./VERICONTEXT_FRAMEWORK.md) · [Protocol B0–B4](./VERICONTEXT_PROTOCOL_V2.md) · [Task Bank T1–T6](./paper/TASK_BANK_V2.md) · [Phase 0 Audit](./docs/FASE0_AUDITORIA_QUIRURGICA.md) · [Phase 1 Literature](./docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md) · [Cite](#citation)

</div>

---

## Scientific Pivot: From IA-Agent (v1.0) to VeriContext (v2.0)

Following initial review of v1.0, this project shifted from presenting a context-engineering tool (*IA-Agent*) to defending a testable scientific research agenda:

> **How can we govern, retrieve, constrain, and verify the context consumed by AI coding agents during complex software maintenance so that their interventions are technically justifiable, reproducible, and compatible with existing system contracts?**

**Core hypothesis (not assumed as fact):** reliability in agent-assisted maintenance depends not solely on raw model capability, but also on context governance, the integrity of retrieved contracts, and independent evidence verifying the resulting changes.

> [!IMPORTANT]
> **Scope & scientific honesty:** Large institutional platforms (`+800K LOC`) serve as the **motivating domain** for this research—**not** as the empirically validated size of the current synthetic sandbox.

---

## Conceptual Architecture: 4 Layers + Transversal Dimension

| Layer | Name | Responsibility |
| :--- | :--- | :--- |
| **`C1`** | **Context Governance** | Explicit source authority (`A1 > A2 > A3 > A4 > A5`), priority, freshness, and conflict resolution. |
| **`C2`** | **Adaptive Knowledge Retrieval** | Task-driven modular retrieval minimizing both omission and noise. |
| **`C3`** | **Contract & Dependency Integrity** | Preservation of interfaces, SQL schemas, APIs, and RBAC enums (separates *fail-closed* from *fail-open*). |
| **`C4`** | **Evidence-Based Verification** | Evidence tiers `E1–E5`, targeted tests, static checks, diff scope, and security verification. |
| **Transversal** | **Evaluation & Traceability** | Reproducible run bundle (`trace_bundle_id`) capturing sources, decisions, diffs, outputs, and errors. |

Full specification and operational **`MF-01`–`MF-08`** taxonomy (9 fields + Cohen's κ inter-rater protocol): [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md).

---

## Empirical Status & Transparency

### Frozen v1.0 pilot (immutable historical baseline)
- **File:** [`results/runs.csv`](./results/runs.csv) (`26` rows: `12` scored pairs + `1` empty pair `T1-01/gemini-neon`).
- **Observed outcome:** `Baseline = 12/12 (100.0%)` vs. `IA-Agent = 11/12 (91.7%)`, exact McNemar `p = 1.000`.
- **Exploratory finding:** The sole failure (`T5-01`, `run=2`) failed **closed** (enforced `401`/`403`, but checked `'admin'` lowercase instead of `'ADMIN'`). In v2.0, this is cleanly separated as a **contract violation** (`contract_violations`), distinct from a **security regression** (`security_regressions`).
- **Audit & SHA-256 checksums:** [`docs/FASE0_AUDITORIA_QUIRURGICA.md`](./docs/FASE0_AUDITORIA_QUIRURGICA.md).

### VeriContext v2.0 Phased Reconstruction
- [x] **Phase 0:** Surgical baseline audit & SHA-256 freeze of v1.0 artifacts.
- [x] **Phase 1:** Literature matrix, research gap, `RQ1–RQ4`, `H1–H4`, and [`paper/references.bib`](./paper/references.bib) (`31` verified references).
- [x] **Phase 2:** [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md) (`A1–A5` authority, `E1–E5` evidence, operational `MF-01`–`MF-08`).
- [x] **Phase 3:** [`VERICONTEXT_PROTOCOL_V2.md`](./VERICONTEXT_PROTOCOL_V2.md) (**`B0–B4`** ablation), [`paper/TASK_BANK_V2.md`](./paper/TASK_BANK_V2.md) (`24` tasks `T1–T6` + `4` controls), and [`results/runs_v2.template.csv`](./results/runs_v2.template.csv).
- [x] **Phase 4:** [`benchmark_sandbox/verify_v2.py`](./benchmark_sandbox/verify_v2.py) (`V-01`–`V-10` fixed), [`paper/analyze_results_v2.py`](./paper/analyze_results_v2.py) (`A-01`–`A-08` fixed), [`tests/test_vericontext_v2.py`](./tests/test_vericontext_v2.py) (`14/14 PASS`), [`LICENSE`](./LICENSE), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md), and refreshed [`index.html`](./index.html).
- [ ] **Phase 5:** Calibration pilot with complete token/latency telemetry and power analysis.
- [ ] **Phase 6:** Confirmatory `B0–B4` execution and inferential analysis (Holm-Bonferroni / GLMM).
- [ ] **Phase 7:** Error forensics and inter-rater reliability validation (Cohen's κ).
- [ ] **Phase 8:** VeriContext v2.0 12-section manuscript and replication package.

---

## Quick Verification

```bash
# Run unit tests and v1.0 baseline immutability checks
py -m unittest discover -s tests -v

# Run v2.0 verifier on the synthetic sandbox
py benchmark_sandbox/verify_v2.py --all

# Run v2.0 statistical analysis pipeline (B0-B4, Holm-Bonferroni, Cliff's delta, bootstrap CI)
py paper/analyze_results_v2.py --input results/runs_v2.csv --out paper/summary_report_v2.md
```

*(On Linux/macOS replace `py` with `python3`.)*

---

## Governance, Privacy & License

- **License:** [MIT License](./LICENSE).
- **Contributing:** [`CONTRIBUTING.md`](./CONTRIBUTING.md).
- **Security Policy:** [`SECURITY.md`](./SECURITY.md).
- **Privacy:** Zero proprietary source code, credentials, confidential schemas, or institutional personal data.

---

## Citation

<details>
<summary>Show historical BibTeX citation (Zenodo v1.0.1 — DOI: 10.5281/zenodo.25423271)</summary>

```bibtex
@misc{mejia2026iaagent,
  author       = {Mejía Romero, Luis Leonel},
  title        = {Context Engineering at Institutional Scale: Governing AI Coding Agents Across 800,000+ Lines of Code},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v1.0.1},
  doi          = {10.5281/zenodo.25423271},
  url          = {https://doi.org/10.5281/zenodo.25423271},
  note         = {Historical v1.0 archive; active v2.0 framework: VeriContext (https://leonel59.github.io/IA-Agent/)}
}
```

</details>

---

## Author

**Luis Leonel Mejía Romero**  
Systems Engineer · DICIHT — Universidad Nacional Autónoma de Honduras (UNAH)  
[ORCID](https://orcid.org/0009-0002-4199-7460) · [GitHub](https://github.com/Leonel59) · [Interactive Site](https://leonel59.github.io/IA-Agent/)
