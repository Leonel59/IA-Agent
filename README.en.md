<div align="center">

**Languages:** [Español](./README.md) · **English**

# Institutional-Scale AI: +800K Lines of Code

**Context Engineering, Agent Architecture, and Technical Governance for Real-World Enterprise Systems**

*Case study grounded in UNAH's SGI (Institutional Management System) ecosystem*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25423271.svg)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Case_Study-GitHub_Pages-0071e3?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Stack](https://img.shields.io/badge/Stack-Angular_18_%7C_Node.js_%7C_SQL_Server-1d1d1f?style=flat-square)](https://github.com/Leonel59/IA-Agent)
[![Methodology](https://img.shields.io/badge/Method-Context_Engineering-5e5ce6?style=flat-square)](./CONTEXT_SYSTEMATIZATION.md)
[![Benchmark](https://img.shields.io/badge/Benchmark-Protocol_v1.0-30d158?style=flat-square)](./RESEARCH_PROTOCOL.md)
[![Status](https://img.shields.io/badge/Preprint-Preprints.org_252074_(Pending_Check)-0ea5e9?style=flat-square)](./paper/main.tex)

[Interactive Site](https://leonel59.github.io/IA-Agent/) · [Architecture](#the-4-pillars-of-context-architecture) · [Systematization](./CONTEXT_SYSTEMATIZATION.md) · [Protocol](./RESEARCH_PROTOCOL.md) · [AGENTS.md Template](./templates/AGENTS.template.md) · [Cite](#how-to-cite)

</div>

---

## <img src="./assets/icons/target.svg" width="17" height="17" align="center" alt="" /> &nbsp;Core Thesis

> **In real-world software, language models do not fail from a lack of intelligence—they fail from a lack of context architecture.**

Demos showing AI building apps in 30 seconds do not reflect maintaining institutional systems spanning **hundreds of thousands of lines of code**, security audits, strict role-based access control (RBAC), and relational databases with critical logic inside stored procedures.

This repository documents and standardizes a practical **Context Engineering** methodology designed so AI coding agents operate with **surgical reads, respect for system contracts, and zero destructive edits**, alongside an interactive bilingual site, a formal systematization, a synthetic benchmark sandbox, and a **preprint submitted to *Preprints.org* (ID `252074`, pending screening)**.

---

## <img src="./assets/icons/globe.svg" width="17" height="17" align="center" alt="" /> &nbsp;Interactive Experience

The live site at **[leonel59.github.io/IA-Agent](https://leonel59.github.io/IA-Agent/)** includes:

- **Visual contrast:** naive prompting vs. governed Context Engineering on massive codebases.
- **Real-time animations** (`Canvas` at 60 FPS) illustrating a governed agent workflow.
- **Failure-mode explorer (`MF-01`–`MF-08`)** filterable by context layer (`C1–C4`).
- **Interactive `AGENTS.md` generator** with live preview, copy, and `.md` download.
- **2026 model role profile:** `Gemini Carbon`, `Orchestrator (Neon + Helium)`, `Gemini Neon`, `Gemini Helium`, `Claude Opus 5.5`, `Claude Sonnet 5.5`, and `Cursor Composer 2.5`.
- **Full ES / EN toggle** and **Light / Dark modes**.

---

## <img src="./assets/icons/layers.svg" width="17" height="17" align="center" alt="" /> &nbsp;The 4 Pillars of Context Architecture

The goal is not merely expanding the context window, but **increasing the purity, relevance, and traceability** of everything entering it.

<p align="center">
  <img src="./assets/architecture-context-engineering.en.svg" width="100%" alt="Context Engineering Architecture — 4 Layers and 6-Phase Lifecycle" />
</p>

| Pillar | Role in the system | Failure mode prevented |
| :--- | :--- | :--- |
| **1. `AGENTS.md` (C1)** | Defines boundaries, shell rules, security policy, and partial-read thresholds (`>= 1,000` lines). | Context overflow and out-of-scope edits. |
| **2. Modular Skills (C2)** | Loads specialized domain standards **only** when the task requires them. | Prompt noise and generic advice. |
| **3. Schema & Contract Maps (C3)** | Surfaces real tables, views, enums, and stored procedures through scoped searches. | Hallucinated columns, routes, and SPs. |
| **4. Atomic Verification (C4)** | Enforces a server-side security checklist and targeted automated checks. | Silent regressions and security bypasses. |

---

## <img src="./assets/icons/flask.svg" width="17" height="17" align="center" alt="" /> &nbsp;Empirical Status & Transparency

- **Pilot dataset (`results/runs.csv`):** `N = 12` scored paired runs (`24` executions) comparing unconstrained *Baseline* vs. *IA-Agent* across two rounds (IDE pilot + isolated CLI round with symptom-only prompts).
- **Results:** *Baseline* `12/12 (100.0%)` vs. *IA-Agent* `11/12 (91.7%)`, exact McNemar `p = 1.000`, `0` out-of-scope edits. The single failure (`T5-01`) failed **closed** (correctly enforced `401`/`403`, but checked `'admin'` lowercase instead of `'ADMIN'`), illustrating why explicit Layer C3 contracts matter.
- **Replication package:** archived permanently on Zenodo (**[`10.5281/zenodo.25423271`](https://doi.org/10.5281/zenodo.25423271)**, release `v1.0.1`).

> [!NOTE]
> The model role profiles shown on the web page are **qualitative operational references**, not official third-party benchmark scores.

---

## <img src="./assets/icons/folder.svg" width="17" height="17" align="center" alt="" /> &nbsp;Repository Structure

```text
IA-Agent/
├── index.html                        # Interactive case study (ES/EN, Dark/Light, Generator, Explorer)
├── README.md                         # Primary documentation (Spanish)
├── README.en.md                      # English documentation (this file)
├── CONTEXT_SYSTEMATIZATION.md        # 4-layer taxonomy, decision matrix, MF-01..MF-08, maturity model
├── RESEARCH_PROTOCOL.md              # Reproducible paired empirical protocol + pilot v2 learnings
├── paper/
│   ├── main.tex                      # Extended IMRyD manuscript (LaTeX / Overleaf)
│   ├── references.bib                # 26 verified academic references (BibTeX)
│   ├── TASK_BANK.md                  # 24 anonymized benchmark tasks (T1–T6)
│   ├── analyze_results.py            # Statistical script (Wilcoxon/Sign, exact McNemar, LaTeX tables)
│   ├── summary_report.md             # Generated pilot statistical summary
│   ├── tables_generated.tex          # Generated LaTeX table
│   └── ieee_software/                # Prior IEEE Software draft & cover letter (archived)
├── results/
│   ├── runs.template.csv             # Clean CSV schema template
│   └── runs.csv                      # Scored pilot runs (12 pairs / 24 executions)
├── benchmark_sandbox/
│   ├── build_sandbox.py              # Deterministic synthetic fixture generator
│   ├── verify.py                     # Automated verifier (task_pass, OOS, security, WCAG 2.2)
│   ├── AGENTS.md                     # Rules loaded only in Condition B (ia_agent)
│   └── src/                          # Synthetic fixtures (>3.5K LOC, 5 siblings, API, SQL, RBAC, CSS)
├── templates/
│   └── AGENTS.template.md            # Generic, anonymized reusable template
├── assets/
│   ├── architecture-context-engineering.svg
│   ├── favicon.svg
│   └── icons/                        # Monochrome macOS / SF-Symbols-inspired SVG icons
└── .github/workflows/pages.yml       # GitHub Pages workflow
```

---

## <img src="./assets/icons/terminal.svg" width="17" height="17" align="center" alt="" /> &nbsp;Quick Start

1. Copy [`templates/AGENTS.template.md`](./templates/AGENTS.template.md) to your repository root as `AGENTS.md` (or use the interactive generator on the live site).
2. To run the synthetic verifier locally:
   ```bash
   python benchmark_sandbox/build_sandbox.py
   python benchmark_sandbox/verify.py --all
   ```
3. To regenerate the statistical report and LaTeX table:
   ```bash
   python paper/analyze_results.py --input results/runs.csv --out paper
   ```

---

## <img src="./assets/icons/shield.svg" width="17" height="17" align="center" alt="" /> &nbsp;Privacy, Security & Ethics

This repository contains **no proprietary source code, credentials, tokens, confidential schemas, internal URLs, or personal institutional data**. All examples, templates, and sandbox fixtures are **anonymized or synthetic**.

---

## <img src="./assets/icons/roadmap.svg" width="17" height="17" align="center" alt="" /> &nbsp;Status & Roadmap

- [x] Interactive bilingual case study deployed on GitHub Pages (`index.html`).
- [x] Open reusable template [`templates/AGENTS.template.md`](./templates/AGENTS.template.md) and interactive generator.
- [x] Formal systematization [`CONTEXT_SYSTEMATIZATION.md`](./CONTEXT_SYSTEMATIZATION.md) and empirical protocol [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md).
- [x] Reproducible synthetic sandbox + automated verifier (`benchmark_sandbox/verify.py`).
- [x] Pilot evaluation recorded (`12` pairs, `24` executions) and analyzed (`paper/summary_report.md`).
- [x] Replication package archived with official **Zenodo DOI: [`10.5281/zenodo.25423271`](https://doi.org/10.5281/zenodo.25423271)**.
- [x] **Preprint submitted to *Preprints.org* (ID `252074`, pending screening).** *(Prior *IEEE Software* submission desk-rejected on Dec 21, 2026.)*
- [ ] Follow-up expansion (`N >= 24` multi-file tasks with provider token telemetry).

---

## <img src="./assets/icons/book.svg" width="17" height="17" align="center" alt="" /> &nbsp;Citation

<details>
<summary>Show BibTeX citation (DOI: 10.5281/zenodo.25423271)</summary>

```bibtex
@misc{mejia2026iaagent,
  author       = {Mejía Romero, Luis Leonel},
  title        = {Context Engineering at Institutional Scale: Governing AI Coding Agents Across 800,000+ Lines of Code},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v1.0.1},
  doi          = {10.5281/zenodo.25423271},
  url          = {https://doi.org/10.5281/zenodo.25423271},
  note         = {Interactive case study: https://leonel59.github.io/IA-Agent/}
}
```

</details>

---

## <img src="./assets/icons/person.svg" width="17" height="17" align="center" alt="" /> &nbsp;Author

**Luis Leonel Mejía Romero**  
Systems Engineer · Full-Stack Developer, DICIHT — Universidad Nacional Autónoma de Honduras (UNAH)  
[ORCID](https://orcid.org/0009-0002-4199-7460) · [GitHub](https://github.com/Leonel59) · [Interactive Site](https://leonel59.github.io/IA-Agent/) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25423271)
