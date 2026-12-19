# Kit de Envío a Revista Q1/Q2 y Archivo Reproducible (`$0`)

> Guía práctica para pasar de este paquete preparado a un **envío real, competitivo y gratuito** en revistas de Ingeniería de Software Empírica (verificando siempre el cuartil SJR/JCR vigente y la ausencia de *submission fee* antes de enviar).

---

## 1. Revistas Candidatas (`Subscription / Hybrid` = `$0` para el autor)

| Revista | Editorial | Enfoque ideal | Opción `$0` |
| :--- | :--- | :--- | :--- |
| *Journal of Systems and Software (JSS)* | Elsevier | Arquitectura, mantenimiento, herramientas y estudios empíricos. | Sí (*Subscription*) |
| *Information and Software Technology (IST)* | Elsevier | Ingeniería de software empírica, reproducibilidad y calidad. | Sí (*Subscription*) |
| *Empirical Software Engineering (EMSE)* | Springer | Estudios controlados rigurosos, replicabilidad y validez. | Sí (*Subscription*) |
| *Automated Software Engineering (ASEJ)* | Springer | Automatización, agentes de software y gobernanza técnica. | Sí (*Subscription*) |

*Nota:* si decides evaluar una revista **Open Access** (como *SoftwareX* o *IEEE Access*), revisa si existe exención (*waiver*) por país (Research4Life) o apoyo institucional antes de enviar.

---

## 2. Cómo Obtener un DOI Gratis en Zenodo (5 minutos)

1. Cuando `results/runs.csv` tenga tus datos reales anonimizados, ejecuta `python paper/analyze_results.py --input results/runs.csv --out paper/`.
2. Haz un release en GitHub con tag **`v1.0.0`** (ej. *"IA-Agent Replication Package v1.0.0"*).
3. Entra a **[zenodo.org](https://zenodo.org)** con tu cuenta de GitHub → *GitHub* → activa el toggle de `Leonel59/IA-Agent`.
4. Zenodo genera automáticamente un **DOI oficial gratuito** para tu paquete de replicabilidad (y también puedes subir el preprint PDF ahí mismo).
5. Cita ese DOI en la sección *Data Availability* de `paper/main.tex` y activa el bloque `BibTeX` en `index.html`.

---

## 3. Plantilla de *Cover Letter* para el Editor

```text
Dear Editor-in-Chief,

We are pleased to submit our manuscript entitled "Context Engineering for Large-Scale Institutional Software Maintenance: A Governance Framework and Reproducible Empirical Protocol" for consideration in [Journal Name].

While LLM coding agents perform well on isolated benchmarks, maintaining large audited institutional systems (>800K LOC) exposes recurring operational failures such as context overflow, build-artifact pollution, schema hallucination, scope creep, duplicate-family drift, and server-side security omissions. Our work contributes:

1. A four-layer Context Engineering taxonomy (C1-C4) separating invariant constitutional rules, on-demand modular skills, scoped contract discovery, and verification evidence.
2. A systematized catalog of eight failure modes (MF-01 to MF-08) mapped to concrete countermeasures and a four-level maturity model.
3. A paired empirical evaluation across [N] tasks and [M] model tiers comparing an unconstrained Baseline against the governed IA-Agent workflow using non-parametric statistical tests (Wilcoxon signed-rank and exact McNemar).
4. An anonymized, open replication package (protocol, task bank, analysis scripts, and reusable AGENTS.md template) archived at [Zenodo DOI].

This manuscript is original, has not been published previously, and is not under consideration elsewhere. No proprietary institutional code or personal data are included. All authors have approved the manuscript and declare no conflicts of interest.

Sincerely,
Luis Leonel Mejía Romero
Universidad Nacional Autónoma de Honduras (UNAH)
[Email] | [ORCID]
```

---

## 4. Autoevaluación Pre-Envío (Para Evitar *Desk Reject*)

- [ ] **Ningún `[PENDING]` ni marcador vacío** queda en `paper/main.tex`.
- [ ] `results/runs.csv` contiene **corridas reales** (`>= 24` tareas pareadas, idealmente `2–3` repeticiones y `>= 2` modelos).
- [ ] `paper/analyze_results.py` se ejecutó sin errores y generó `tables_generated.tex` y `summary_report.md`.
- [ ] Las **cifras del Abstract, Results, README e `index.html` coinciden exactamente**.
- [ ] **25–40 referencias académicas reales** (verificadas en Google Scholar / Crossref / DBLP, sin DOIs inventados).
- [ ] **Cero datos privados, credenciales o código confidencial** de la UNAH en el paquete público.
- [ ] Formato ajustado a la guía de autores de la revista elegida (límite de páginas, clase LaTeX, *CRediT author statement*, *Declaration of Competing Interest*).
- [ ] DOI de **Zenodo** activo e incluido en *Data Availability*.
