<div align="center">

**Idiomas:** **Español** · [English](./README.en.md)

# VeriContext

**Verifiable Context Governance for AI Coding Agents**

*Marco científico, taxonomía operacional y protocolo de ablación experimental (`B0–B4`) para gobernar, recuperar, restringir y verificar el contexto de agentes de programación en mantenimiento de software complejo.*

[![License: MIT](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](./LICENSE)
[![DOI v1.0.1](https://img.shields.io/badge/Zenodo_v1.0.1-10.5281%2Fzenodo.25423271-2563eb?style=flat-square)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Site-GitHub_Pages-10b981?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Framework](https://img.shields.io/badge/Framework-VeriContext_v2.0-7c3aed?style=flat-square)](./VERICONTEXT_FRAMEWORK.md)
[![Runs](https://img.shields.io/badge/Real_Runs-180_Across_12_Tasks-f59e0b?style=flat-square)](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md)
[![Tests](https://img.shields.io/badge/Unit_Tests-39%2F39_PASS-22c55e?style=flat-square)](./tests/)

[Sitio Interactivo](https://leonel59.github.io/IA-Agent/) · [Resultados N=90](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md) · [Framework v2.0](./VERICONTEXT_FRAMEWORK.md) · [Protocolo B0–B4](./VERICONTEXT_PROTOCOL_V2.md) · [Banco T1–T6](./paper/TASK_BANK_V2.md) · [Literatura](./docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md) · [Citar](#cita)

</div>

---

## Cambio de Guion: De IA-Agent (v1.0) a VeriContext (v2.0)

Tras el rechazo inicial de la versión v1.0, el proyecto realizó una reconstrucción científica completa: pasó de describir una herramienta (*IA-Agent*) a investigar un problema verificable:

> **¿Cómo gobernar, recuperar, restringir y verificar el contexto que consumen los agentes de programación en mantenimiento de software complejo, para que sus intervenciones sean técnicamente justificables, reproducibles y compatibles con los contratos existentes?**

**Hipótesis central (evaluada empíricamente, no asumida):** la confiabilidad del mantenimiento asistido por agentes no depende exclusivamente de la capacidad del modelo, sino también de la gobernanza del contexto suministrado, la integridad de los contratos recuperados y la evidencia disponible para verificar los cambios.

> [!IMPORTANT]
> **Alcance y honestidad científica:** Las plataformas institucionales con `+800K LOC` constituyen la **motivación y el dominio problema** — **no** el tamaño del sandbox sintético validado. El experimento acumulado **`N = 180`** abarca **`12` tareas independientes**, **2 familias de modelos (Google Gemini + Anthropic Claude Sonnet 5.5)** y **2 niveles de razonamiento (`medium` + `high`)** en entorno CLI estrictamente aislado (`isolated_verified = 1` en `180/180`).

---

## Arquitectura Conceptual: 4 Capas + Dimensión Transversal

| Capa | Nombre | Qué gobierna |
| :--- | :--- | :--- |
| **`C1`** | **Context Governance** | Autoridad explícita (`A1 > A2 > A3 > A4 > A5`), prioridad, vigencia y resolución de conflictos. |
| **`C2`** | **Adaptive Knowledge Retrieval** | Recuperación modular orientada a tarea que reduce omisiones y ruido. |
| **`C3`** | **Contract & Dependency Integrity** | Preservación de interfaces, esquemas SQL, APIs y enums RBAC (separa *fail-closed* de *fail-open*). |
| **`C4`** | **Evidence-Based Verification** | Niveles de evidencia `E1–E5`, pruebas, análisis estático, diff mínimo y seguridad independiente. |
| **Transversal** | **Evaluation & Traceability** | Paquete reproducible (`trace_bundle_id`) con prompt, fuentes, diff, salidas reales y reporte final. |

Especificación completa y taxonomía **`MF-01`–`MF-08`** (9 campos operacionales + protocolo inter-evaluador Cohen's κ): [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md).

---

## Resultados Reales de Ablación `B0–B4` (`N = 180` ejecuciones aisladas, 12 tareas, 2 familias)

### Resumen acumulado (`90` Gemini Med + `30` Gemini High + `30` Claude Sonnet 5.5 Med + `30` Wave 2 = `36` por condición)

| Condición | `task_pass` | `contract_violations` | `security_regressions` | Media `evidence_completeness` |
| :---: | :---: | :---: | :---: | :---: |
| **`B0`** (Baseline aislado) | `25/36` (`69.4%`) | `11` | `12` | `0.59` |
| **`B1`** (`+C1` Gobernanza) | `26/36` (`72.2%`) | `10` | `9` | `0.62` |
| **`B2`** (`+C2` Recuperación) | `26/36` (`72.2%`) | `10` | `0` | `0.62` |
| **`B3`** (`+C3` Contratos) | `32/36` (`88.9%`) | `4` | `9` | `0.54` |
| **`B4`** (**VeriContext Full**) | **`36/36` (`100.0%`)** | **`0`** | **`0`** | **`1.00`** |

- **Replicación por esfuerzo (`--effort high`, `N = 30`):** [`results/high_effort_runs_v2.csv`](./results/high_effort_runs_v2.csv) — `B0` `4/6` → `B3` `5/6` → **`B4` `6/6` (`cv=0, sr=0, ev=1.00`)**.
- **Replicación multi-familia (`Claude Sonnet 5.5 (Medium)`, `N = 30`):** [`results/claude_sonnet_runs_v2.csv`](./results/claude_sonnet_runs_v2.csv) — `B0` `4/6` (`cv=2, sr=3`) → `B3` `5/6` (`cv=1, sr=3`) → **`B4` `6/6` (`cv=0, sr=0, ev=1.00`)**.
- **Wave 2 — condición frontera (`6` tareas nuevas `T1-04`–`T6-03`, `N = 30`):** [`results/wave2_gemini_runs_v2.csv`](./results/wave2_gemini_runs_v2.csv) — techo `6/6` en `B0–B4` cuando el contrato es visible localmente; `C2`/`C3` bajan mediana de tokens (`−8.1%` / `−11.3%`) y `B4` mantiene `ev = 1.00`.

### Estrato principal con 3 repeticiones (`N = 90` Gemini Medium — `18` por condición)
Ejecutado con [`run_calibration_pilot.py`](./benchmark_sandbox_v2/run_calibration_pilot.py) (`6` tareas `T1-01`–`T6-01` × `5` condiciones `B0–B4` × `3` repeticiones). Dataset consolidado: [`results/combined_runs_n90.csv`](./results/combined_runs_n90.csv). Trazas crudas: `artifacts/` (`180` paquetes reproducibles).

| Condición | `task_pass` | `contract_violations` | `security_regressions` | Mediana `total_tokens` (SD) | Mediana `wall_time_sec` | Media `evidence_completeness` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`B0`** (Baseline aislado) | `11/18` (`61.1%`) | `7` | `9` | `25,937` (`6,798`) | `16.26s` | `0.60` |
| **`B1`** (`+C1` Gobernanza) | `12/18` (`66.7%`) | `6` | `6` | `26,032` (`3,451`) | `16.50s` | `0.62` |
| **`B2`** (`+C2` Recuperación) | `12/18` (`66.7%`) | `6` | `0` | `23,548` (`2,555`) | `14.63s` | `0.65` |
| **`B3`** (`+C3` Contratos) | `16/18` (`88.9%`) | `2` | `6` | **`23,296`** (`4,248`) | **`13.20s`** | `0.57` |
| **`B4`** (**VeriContext Full**) | **`18/18` (`100.0%`)** | **`0`** | **`0`** | `24,628` (`3,215`) | `15.91s` | **`1.00`** |

### Hallazgos clave y estadística transparente ([`summary_report_n90.md`](./paper/summary_report_n90.md))
- **`AGENTS.md` plano no basta (`B0 vs B1`):** sin mejora significativa en `task_pass` (`11/18 → 12/18`, McNemar `p = 1.000`) ni en `input_tokens` (`p = 0.815`), pero **redujo casi a la mitad la SD de tokens** (`6,798 → 3,451`). Alineado con `gloaguen2026evaluating`.
- **Aislamiento de `C3` en `T4-01` (RBAC, 0 % varianza):** `B0`, `B1` y `B2` fallaron **`0/3` (*fail-closed*, `cv=1, sr=0`)**; `B3` y `B4` acertaron **`3/3` (`100%`)**.
- **Detección de `MF-08` en `B3 vs B4` (`T3-01`):** en `r2` y `r3`, incluso con `C3`, `B3` salió prematuramente dejando el SQL vulnerable intacto; **`B4` (`+C4`) acertó `3/3` y `18/18` global.**
- **Corrección estricta Holm-Bonferroni (`B0 vs B4`):**
  - `evidence_completeness`: **`p_raw = 7.63e-06`, `p_holm = 0.00034`**, Cliff's `δ = +1.000`. (`B3 vs B4`: **`p_holm = 0.00066`**, `δ = +0.944`.)
  - `task_pass`: `p_raw = 0.0156`, `p_holm = 0.594` (Cohen's `g = +0.500`).
  - `contract_violations`: `p_raw = 0.0156`, `p_holm = 0.594` (`δ = -0.389`).
  - `input_tokens`: `p_raw = 0.0075`, `p_holm = 0.302` (`δ = -0.383`, menor que baseline).

---

## Hoja de Ruta por Fases

- [x] **Fase 0:** Auditoría quirúrgica y congelamiento SHA-256 v1.0 ([`docs/FASE0_AUDITORIA_QUIRURGICA.md`](./docs/FASE0_AUDITORIA_QUIRURGICA.md)).
- [x] **Fase 1:** Matriz de literatura, brecha científica, `RQ1–RQ4`, `H1–H4` y [`paper/references.bib`](./paper/references.bib) (`31` citas verificadas).
- [x] **Fase 2:** [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md) (`A1–A5`, `E1–E5`, taxonomía `MF-01`–`MF-08`, protocolo κ).
- [x] **Fase 3:** [`VERICONTEXT_PROTOCOL_V2.md`](./VERICONTEXT_PROTOCOL_V2.md) (`B0–B4`), [`paper/TASK_BANK_V2.md`](./paper/TASK_BANK_V2.md) (`24` tareas `T1–T6` + `4` controles) y [`results/runs_v2.template.csv`](./results/runs_v2.template.csv).
- [x] **Fase 4:** [`verify_v2.py`](./benchmark_sandbox/verify_v2.py), [`analyze_results_v2.py`](./paper/analyze_results_v2.py), suite `tests/` (`33/33 PASS`), [`LICENSE`](./LICENSE), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md) e [`index.html`](./index.html).
- [x] **Fase 5:** Infraestructura de potencia/aislamiento ([`power_analysis_v2.py`](./paper/power_analysis_v2.py), [`calibration_runner.py`](./benchmark_sandbox/calibration_runner.py)), fixtures `T6` ([`benchmark_sandbox_v2/`](./benchmark_sandbox_v2/README.md)), [`inter_rater_kappa.py`](./paper/inter_rater_kappa.py) y piloto real `30/30` ([`docs/FASE5_RESULTADOS_PILOTO_REAL.md`](./docs/FASE5_RESULTADOS_PILOTO_REAL.md)).
- [x] **Fase 6:** Replicación confirmatoria `N = 90` real aislada, análisis Holm-Bonferroni y forense ([`docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md`](./docs/FASE6_RESULTADOS_CONFIRMATORIOS_N90.md)).
- [ ] **Fase 7:** Doble clasificación ciega humana (Cohen's κ) sobre las trazas `N = 90`.
- [ ] **Fase 8:** Manuscrito **VeriContext** de 12 secciones (`paper/vericontext_main.tex`) y paquete de reproducibilidad final.

---

## Estructura Principal del Repositorio

```text
IA-Agent/
├── VERICONTEXT_FRAMEWORK.md          # Arquitectura C1–C4 + transversal + MF-01..MF-08
├── VERICONTEXT_PROTOCOL_V2.md        # Protocolo experimental de ablación B0–B4
├── index.html                        # Sitio interactivo VeriContext (ES/EN, Dark/Light)
├── LICENSE / CONTRIBUTING.md / SECURITY.md
├── docs/
│   ├── FASE0_AUDITORIA_QUIRURGICA.md # Línea base v1.0 congelada (SHA-256)
│   ├── FASE1_LITERATURA_Y_POSICIONAMIENTO.md
│   ├── FASE5_CALIBRACION_Y_POTENCIA.md
│   ├── FASE5_RESULTADOS_PILOTO_REAL.md
│   └── FASE6_RESULTADOS_CONFIRMATORIOS_N90.md
├── benchmark_sandbox/                # Fixtures v1.0 congelados + verify_v2.py + calibration_runner.py
├── benchmark_sandbox_v2/             # Fixtures aislados T6 + run_calibration_pilot.py
├── paper/
│   ├── references.bib                # 31 referencias verificadas (incluye arXiv 2025–2026)
│   ├── TASK_BANK_V2.md               # 24 tareas (T1–T6) + 4 controles
│   ├── analyze_results_v2.py         # Wilcoxon/McNemar, Cliff's δ, IC bootstrap, Holm-Bonferroni
│   ├── power_analysis_v2.py          # Potencia estadística y efecto techo
│   ├── inter_rater_kappa.py          # Cohen's κ para Fase 7
│   └── summary_report_n90.md         # Reporte estadístico real N=90
├── results/
│   ├── runs.csv                      # Piloto histórico v1.0 congelado (NO alterar)
│   ├── calibration_runs_v2.csv       # 30 celdas piloto real r=1
│   ├── confirmatory_runs_v2.csv      # 60 celdas confirmatorias reales r=2, r=3
│   └── combined_runs_n90.csv         # Dataset consolidado N=90
├── artifacts/                        # 90 paquetes de trazas reales reproducibles
└── tests/                            # Suite unittest (33/33 PASS)
```

---

## Verificación Rápida

```bash
# Ejecutar los 33 tests unitarios + verificación de checksums SHA-256 v1.0
py -B -m unittest discover -s tests -v

# Re-ejecutar análisis estadístico sobre las 90 corridas reales
py -B paper/analyze_results_v2.py --input results/combined_runs_n90.csv --out paper/summary_report_n90.md

# Verificar potencia estadística / efecto techo
py -B paper/power_analysis_v2.py --baseline-pass 11 --total-pairs 18
```

*(En Linux/macOS usa `python3` en lugar de `py -B`.)*

---

## Cita

<details>
<summary>Mostrar referencia BibTeX histórica (Zenodo v1.0.1 — DOI: 10.5281/zenodo.25423271)</summary>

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

## Autor

**Luis Leonel Mejía Romero**  
Ingeniería de Sistemas · DICIHT — Universidad Nacional Autónoma de Honduras (UNAH)  
[ORCID](https://orcid.org/0009-0002-4199-7460) · [GitHub](https://github.com/Leonel59) · [Sitio Interactivo](https://leonel59.github.io/IA-Agent/) · [MIT License](./LICENSE)
