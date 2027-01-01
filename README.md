<div align="center">

**Idiomas:** **Español** · [English](./README.en.md)

# VeriContext

**Verifiable Context Governance for AI Coding Agents**

*Marco científico y protocolo experimental para gobernar, recuperar, restringir y verificar el contexto de agentes de programación en mantenimiento de software complejo.*

[![License: MIT](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](./LICENSE)
[![DOI v1.0.1](https://img.shields.io/badge/Zenodo_v1.0.1-10.5281%2Fzenodo.25423271-2563eb?style=flat-square)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Site-GitHub_Pages-10b981?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Framework](https://img.shields.io/badge/Framework-VeriContext_v2.0-7c3aed?style=flat-square)](./VERICONTEXT_FRAMEWORK.md)
[![Protocol](https://img.shields.io/badge/Protocol-Ablation_B0--B4-f59e0b?style=flat-square)](./VERICONTEXT_PROTOCOL_V2.md)
[![Tests](https://img.shields.io/badge/Unit_Tests-14%2F14_PASS-22c55e?style=flat-square)](./tests/test_vericontext_v2.py)

[Sitio Interactivo](https://leonel59.github.io/IA-Agent/) · [Framework v2.0](./VERICONTEXT_FRAMEWORK.md) · [Protocolo B0–B4](./VERICONTEXT_PROTOCOL_V2.md) · [Banco T1–T6](./paper/TASK_BANK_V2.md) · [Auditoría Fase 0](./docs/FASE0_AUDITORIA_QUIRURGICA.md) · [Literatura Fase 1](./docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md) · [Citar](#cita)

</div>

---

## Cambio de Guion: De IA-Agent (v1.0) a VeriContext (v2.0)

Tras la revisión inicial de la versión v1.0, el proyecto evolucionó desde una propuesta centrada en una implementación (*IA-Agent: Context Engineering*) hacia una investigación formal sobre un problema científico más profundo:

> **¿Cómo gobernar, recuperar, restringir y verificar el contexto que consumen los agentes de programación en mantenimiento de software complejo, para que sus intervenciones sean técnicamente justificables, reproducibles y compatibles con los contratos existentes?**

**Hipótesis central (no asumida como hecho):** la confiabilidad del mantenimiento asistido por agentes no depende exclusivamente de la capacidad del modelo, sino también de la gobernanza del contexto suministrado, la integridad de los contratos recuperados y la evidencia disponible para verificar los cambios.

> [!IMPORTANT]
> **Alcance y honestidad científica:** Las plataformas institucionales con cientos de miles de líneas de código (`+800K LOC`) constituyen la **motivación y el dominio problema** de esta investigación — **no** el tamaño del sandbox sintético actualmente validado.

---

## Arquitectura Conceptual: 4 Capas + Dimensión Transversal

| Capa | Nombre | Qué gobierna |
| :--- | :--- | :--- |
| **`C1`** | **Context Governance** | Autoridad explícita (`A1 > A2 > A3 > A4 > A5`), prioridad, vigencia y resolución de conflictos. |
| **`C2`** | **Adaptive Knowledge Retrieval** | Recuperación modular orientada a tarea que reduce omisiones y ruido. |
| **`C3`** | **Contract & Dependency Integrity** | Preservación de interfaces, esquemas SQL, APIs y enums RBAC (separa *fail-closed* de *fail-open*). |
| **`C4`** | **Evidence-Based Verification** | Niveles de evidencia `E1–E5`, pruebas, análisis estático, diff mínimo y seguridad independiente. |
| **Transversal** | **Evaluation & Traceability** | Registro reproducible (`trace_bundle_id`) de fuentes, decisiones, diffs, salidas y errores. |

Detalle completo y taxonomía operacional **`MF-01`–`MF-08`** (9 campos + protocolo inter-evaluador con Cohen's κ): [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md).

---

## Estado Empírico y Transparencia Total

### Piloto histórico v1.0 (congelado e inmutable)
- **Archivo:** [`results/runs.csv`](./results/runs.csv) (`26` filas: `12` pares evaluados + `1` par vacío `T1-01/gemini-neon`).
- **Resultado registrado:** `Baseline = 12/12 (100.0%)` vs. `IA-Agent = 11/12 (91.7%)`, McNemar exacto `p = 1.000`.
- **Hallazgo exploratorio clave:** El único fallo (`T5-01`, `run=2`) falló **cerrado** (*fail-closed*: protegió `401`/`403` pero comparó `'admin'` en lugar de `'ADMIN'`). En v2.0 esto se clasifica como **violación contractual** (`contract_violations`), distinta de una **regresión de seguridad** (`security_regressions`).
- **Auditoría y checksums SHA-256:** [`docs/FASE0_AUDITORIA_QUIRURGICA.md`](./docs/FASE0_AUDITORIA_QUIRURGICA.md).

### Reconstrucción VeriContext v2.0 (en ejecución por fases)
- [x] **Fase 0:** Auditoría quirúrgica y congelamiento SHA-256 de la línea base v1.0.
- [x] **Fase 1:** Matriz de literatura, brecha científica, `RQ1–RQ4`, `H1–H4` y [`paper/references.bib`](./paper/references.bib) (`31` referencias verificadas).
- [x] **Fase 2:** [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md) con autoridad `A1–A5`, evidencia `E1–E5` y taxonomía operacional `MF-01`–`MF-08`.
- [x] **Fase 3:** [`VERICONTEXT_PROTOCOL_V2.md`](./VERICONTEXT_PROTOCOL_V2.md) (ablación **`B0–B4`**), [`paper/TASK_BANK_V2.md`](./paper/TASK_BANK_V2.md) (`24` tareas `T1–T6` + `4` controles) y [`results/runs_v2.template.csv`](./results/runs_v2.template.csv).
- [x] **Fase 4:** [`benchmark_sandbox/verify_v2.py`](./benchmark_sandbox/verify_v2.py) (`V-01`–`V-10` corregidos), [`paper/analyze_results_v2.py`](./paper/analyze_results_v2.py) (`A-01`–`A-08` corregidos), suite [`tests/test_vericontext_v2.py`](./tests/test_vericontext_v2.py) (`14/14 PASS`), [`LICENSE`](./LICENSE), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md) y actualización de [`index.html`](./index.html).
- [ ] **Fase 5:** Piloto de calibración con telemetría completa de tokens/latencia y análisis de potencia.
- [ ] **Fase 6:** Ejecución confirmatoria `B0–B4` y análisis inferencial (Holm-Bonferroni / GLMM).
- [ ] **Fase 7:** Forense de prueba y errores + validación inter-evaluador (Cohen's κ).
- [ ] **Fase 8:** Manuscrito VeriContext v2.0 (12 secciones) y paquete de reproducibilidad.

---

## Verificación Rápida

```bash
# Ejecutar suite de pruebas unitarias e integridad de checksums v1.0
py -m unittest discover -s tests -v

# Verificador v2.0 sobre el sandbox sintético
py benchmark_sandbox/verify_v2.py --all

# Pipeline estadístico v2.0 (ablación B0-B4, Holm-Bonferroni, Cliff's delta, IC bootstrap)
py paper/analyze_results_v2.py --input results/runs_v2.csv --out paper/summary_report_v2.md
```

*(En Linux/macOS sustituye `py` por `python3`.)*

---

## Gobernanza, Privacidad y Licencia

- **Licencia:** [MIT License](./LICENSE).
- **Cómo contribuir:** [`CONTRIBUTING.md`](./CONTRIBUTING.md).
- **Seguridad y divulgación responsable:** [`SECURITY.md`](./SECURITY.md).
- **Privacidad:** Cero código fuente privado, credenciales, esquemas confidenciales o datos personales institucionales.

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
[ORCID](https://orcid.org/0009-0002-4199-7460) · [GitHub](https://github.com/Leonel59) · [Sitio Interactivo](https://leonel59.github.io/IA-Agent/)
