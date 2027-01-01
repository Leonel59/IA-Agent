<div align="center">

**Languages:** [Español](./README.md) · **English**

# VeriContext

**Verifiable Context Governance for AI Coding Agents**

*A scientific framework, operational taxonomy, and `B0–B4` ablation protocol to govern, retrieve, constrain, and verify context for coding agents in complex software maintenance.*

[![License: MIT](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](./LICENSE)
[![DOI v1.0.1](https://img.shields.io/badge/Zenodo_v1.0.1-10.5281%2Fzenodo.25423271-2563eb?style=flat-square)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Site-GitHub_Pages-10b981?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Framework](https://img.shields.io/badge/Framework-VeriContext_v2.0-7c3aed?style=flat-square)](./VERICONTEXT_FRAMEWORK.md)
[![Runs](https://img.shields.io/badge/Real_Runs-180_Across_12_Tasks-f59e0b?style=flat-square)](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md)
[![Tests](https://img.shields.io/badge/Unit_Tests-39%2F39_PASS-22c55e?style=flat-square)](./tests/)

[Interactive Site](https://leonel59.github.io/IA-Agent/) · [N=90 Results](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md) · [Framework v2.0](./VERICONTEXT_FRAMEWORK.md) · [Protocol B0–B4](./VERICONTEXT_PROTOCOL_V2.md) · [Task Bank T1–T6](./paper/TASK_BANK_V2.md) · [Literature](./docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md) · [Cite](#citation)

</div>

---

## Scientific Pivot: From IA-Agent (v1.0) to VeriContext (v2.0)

Following initial review of v1.0, this project underwent a full scientific reconstruction—shifting from presenting a tool (*IA-Agent*) to testing a verifiable research question:

> **How can we govern, retrieve, constrain, and verify the context consumed by AI coding agents during complex software maintenance so that their interventions are technically justifiable, reproducible, and compatible with existing system contracts?**

**Core hypothesis (empirically tested, not assumed):** reliability in agent-assisted maintenance depends not solely on raw model capability, but also on context governance, retrieved contract integrity, and independent evidence verifying the changes.

> [!IMPORTANT]
> **Scope & scientific honesty:** Large institutional platforms (`+800K LOC`) serve as the **motivating domain**—**not** the validated size of the synthetic sandbox. The cumulative **`N = 180`** dataset spans **`12` independent tasks**, **2 model families (Google Gemini + Anthropic Claude Sonnet 5.5)**, and **2 reasoning tiers (`medium` + `high`)** in a strictly isolated CLI environment (`isolated_verified = 1` on `180/180`).

---

## Conceptual Architecture: 4 Layers + Transversal Dimension

| Layer | Name | Responsibility |
| :--- | :--- | :--- |
| **`C1`** | **Context Governance** | Explicit authority (`A1 > A2 > A3 > A4 > A5`), priority, freshness, and conflict resolution. |
| **`C2`** | **Adaptive Knowledge Retrieval** | Task-driven modular retrieval minimizing both omission and noise. |
| **`C3`** | **Contract & Dependency Integrity** | Preservation of interfaces, SQL schemas, APIs, and RBAC enums (separates *fail-closed* from *fail-open*). |
| **`C4`** | **Evidence-Based Verification** | Evidence tiers `E1–E5`, targeted tests, static checks, diff scope, and independent security checks. |
| **Transversal** | **Evaluation & Traceability** | Reproducible run bundle (`trace_bundle_id`) capturing prompt, sources, diff, real outputs, and final report. |

Full specification and operational **`MF-01`–`MF-08`** taxonomy (9 fields + Cohen's κ inter-rater protocol): [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md).

---

## Real `B0–B4` Ablation Results (`N = 180` isolated executions, 12 tasks, 2 families)

### Combined summary (`90` Gemini Med + `30` Gemini High + `30` Claude Sonnet 5.5 Med + `30` Wave 2 = `36` per condition)

| Condition | `task_pass` | `contract_violations` | `security_regressions` | Mean `evidence_completeness` |
| :---: | :---: | :---: | :---: | :---: |
| **`B0`** (Isolated baseline) | `25/36` (`69.4%`) | `11` | `12` | `0.59` |
| **`B1`** (`+C1` Governance) | `26/36` (`72.2%`) | `10` | `9` | `0.62` |
| **`B2`** (`+C2` Retrieval) | `26/36` (`72.2%`) | `10` | `0` | `0.62` |
| **`B3`** (`+C3` Contracts) | `32/36` (`88.9%`) | `4` | `9` | `0.54` |
| **`B4`** (**VeriContext Full**) | **`36/36` (`100.0%`)** | **`0`** | **`0`** | **`1.00`** |

- **Cross-effort replication (`--effort high`, `N = 30`):** [`results/high_effort_runs_v2.csv`](./results/high_effort_runs_v2.csv) — `B0` `4/6` → `B3` `5/6` → **`B4` `6/6` (`cv=0, sr=0, ev=1.00`)**.
- **Cross-family replication (`Claude Sonnet 5.5 (Medium)`, `N = 30`):** [`results/claude_sonnet_runs_v2.csv`](./results/claude_sonnet_runs_v2.csv) — `B0` `4/6` (`cv=2, sr=3`) → `B3` `5/6` (`cv=1, sr=3`) → **`B4` `6/6` (`cv=0, sr=0, ev=1.00`)**.
- **Wave 2 — boundary condition (`6` new tasks `T1-04`–`T6-03`, `N = 30`):** [`results/wave2_gemini_runs_v2.csv`](./results/wave2_gemini_runs_v2.csv) — `6/6` ceiling across `B0–B4` when contracts are locally visible; `C2`/`C3` cut median tokens (`−8.1%` / `−11.3%`) and `B4` ensures `ev = 1.00`.

### Primary 3-repetition stratum (`N = 90` Gemini Medium — `18` per condition)
Executed via [`run_calibration_pilot.py`](./benchmark_sandbox_v2/run_calibration_pilot.py) (`6` tasks `T1-01`–`T6-01` × `5` conditions `B0–B4` × `3` repetitions). Consolidated dataset: [`results/combined_runs_n90.csv`](./results/combined_runs_n90.csv). Raw trace bundles: `artifacts/` (`180` reproducible bundles).

| Condition | `task_pass` | `contract_violations` | `security_regressions` | Median `total_tokens` (SD) | Median `wall_time_sec` | Mean `evidence_completeness` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`B0`** (Isolated baseline) | `11/18` (`61.1%`) | `7` | `9` | `25,937` (`6,798`) | `16.26s` | `0.60` |
| **`B1`** (`+C1` Governance) | `12/18` (`66.7%`) | `6` | `6` | `26,032` (`3,451`) | `16.50s` | `0.62` |
| **`B2`** (`+C2` Retrieval) | `12/18` (`66.7%`) | `6` | `0` | `23,548` (`2,555`) | `14.63s` | `0.65` |
| **`B3`** (`+C3` Contracts) | `16/18` (`88.9%`) | `2` | `6` | **`23,296`** (`4,248`) | **`13.20s`** | `0.57` |
| **`B4`** (**VeriContext Full**) | **`18/18` (`100.0%`)** | **`0`** | **`0`** | `24,628` (`3,215`) | `15.91s` | **`1.00`** |

### Key findings & transparent statistics ([`summary_report_n90.md`](./paper/summary_report_n90.md))
- **Flat `AGENTS.md` is not enough (`B0 vs B1`):** no significant gain in `task_pass` (`11/18 → 12/18`, McNemar `p = 1.000`) or `input_tokens` (`p = 0.815`), though it **nearly halved token SD** (`6,798 → 3,451`). Aligns with `gloaguen2026evaluating`.
- **`C3` contract isolation on `T4-01` (RBAC, 0% variance):** `B0`, `B1`, and `B2` failed **`0/3` (*fail-closed*, `cv=1, sr=0`)**; `B3` and `B4` passed **`3/3` (`100%`)**.
- **`MF-08` premature exit caught by `C4` (`B3 vs B4`, `T3-01`):** in `r2` and `r3`, even with `C3`, `B3` exited leaving the vulnerable SQL intact; **`B4` (`+C4`) passed `3/3` and `18/18` overall.**
- **Strict Holm-Bonferroni correction (`B0 vs B4`):**
  - `evidence_completeness`: **`p_raw = 7.63e-06`, `p_holm = 0.00034`**, Cliff's `δ = +1.000`. (`B3 vs B4`: **`p_holm = 0.00066`**, `δ = +0.944`.)
  - `task_pass`: `p_raw = 0.0156`, `p_holm = 0.594` (Cohen's `g = +0.500`).
  - `contract_violations`: `p_raw = 0.0156`, `p_holm = 0.594` (`δ = -0.389`).
  - `input_tokens`: `p_raw = 0.0075`, `p_holm = 0.302` (`δ = -0.383`, lower than baseline).

---

## Phased Reconstruction Roadmap

- [x] **Phase 0:** Surgical baseline audit & SHA-256 freeze of v1.0 ([`docs/FASE0_AUDITORIA_QUIRURGICA.md`](./docs/FASE0_AUDITORIA_QUIRURGICA.md)).
- [x] **Phase 1:** Literature matrix, gap, `RQ1–RQ4`, `H1–H4`, and [`paper/references.bib`](./paper/references.bib) (`31` verified refs).
- [x] **Phase 2:** [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md) (`A1–A5`, `E1–E5`, operational `MF-01`–`MF-08`, κ protocol).
- [x] **Phase 3:** [`VERICONTEXT_PROTOCOL_V2.md`](./VERICONTEXT_PROTOCOL_V2.md) (`B0–B4`), [`paper/TASK_BANK_V2.md`](./paper/TASK_BANK_V2.md) (`24` tasks `T1–T6` + `4` controls), and [`results/runs_v2.template.csv`](./results/runs_v2.template.csv).
- [x] **Phase 4:** [`verify_v2.py`](./benchmark_sandbox/verify_v2.py), [`analyze_results_v2.py`](./paper/analyze_results_v2.py), `tests/` suite (`33/33 PASS`), [`LICENSE`](./LICENSE), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md), and redesigned [`index.html`](./index.html).
- [x] **Phase 5:** Power/isolation tooling ([`power_analysis_v2.py`](./paper/power_analysis_v2.py), [`calibration_runner.py`](./benchmark_sandbox/calibration_runner.py)), `T6` fixtures ([`benchmark_sandbox_v2/`](./benchmark_sandbox_v2/README.md)), [`inter_rater_kappa.py`](./paper/inter_rater_kappa.py), and real `30/30` pilot ([`docs/FASE5_RESULTADOS_PILOTO_REAL.md`](./docs/FASE5_RESULTADOS_PILOTO_REAL.md)).
- [x] **Phase 6:** Confirmatory `N = 90` real isolated replication, Holm-Bonferroni stats, and forensics ([`docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md`](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md)).
- [ ] **Phase 7:** Blinded human dual rating (Cohen's κ) over the `N = 90` trace bundles.
- [ ] **Phase 8:** 12-section **VeriContext** manuscript (`paper/vericontext_main.tex`) and final replication package.

---

## Quick Verification

```bash
# Run all 33 unit tests + v1.0 SHA-256 baseline immutability checks
py -B -m unittest discover -s tests -v

# Recompute statistical report over the 90 real runs
py -B paper/analyze_results_v2.py --input results/combined_runs_n90.csv --out paper/summary_report_n90.md

# Check statistical power / ceiling effect
py -B paper/power_analysis_v2.py --baseline-pass 11 --total-pairs 18
```

*(On Linux/macOS replace `py -B` with `python3`.)*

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
[ORCID](https://orcid.org/0009-0002-4199-7460) · [GitHub](https://github.com/Leonel59) · [Interactive Site](https://leonel59.github.io/IA-Agent/) · [MIT License](./LICENSE)
