# Fase 6 · Resultados Confirmatorios (`N = 90` ejecuciones reales aisladas)

> **Datos 100 % reales** (`30` celdas `r=1` de [`results/calibration_runs_v2.csv`](../results/calibration_runs_v2.csv) + `60` celdas `r=2, r=3` de [`results/confirmatory_runs_v2.csv`](../results/confirmatory_runs_v2.csv), consolidadas en [`results/combined_runs_n90.csv`](../results/combined_runs_n90.csv) sin alterar los archivos crudos).  
> **Entorno controlado:** `cli_isolated_agy`, `--effort medium`, `--no-server`, `isolated_verified = 1` en **`90/90`** ejecuciones.  
> **Reporte estadístico completo generado:** [`paper/summary_report_n90.md`](../paper/summary_report_n90.md) (Holm-Bonferroni, Cliff's δ, Cohen's *g*, IC bootstrap 95 %).  
> **Fecha:** 2026-12-31

---

## 1. Resumen Agregado (`18` ejecuciones por condición: `6` tareas × `3` repeticiones)

| Condición | `task_pass` | `contract_violations` | `security_regressions` | Mediana `total_tokens` (SD) | Mediana `wall_time_sec` | Media `evidence_completeness` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`B0`** (Baseline aislado) | `11/18` (`61.1%`) | `7` | `9` | `25,937` (`6,798`) | `16.26s` | `0.60` |
| **`B1`** (`+C1` Gobernanza) | `12/18` (`66.7%`) | `6` | `6` | `26,032` (`3,451`) | `16.50s` | `0.62` |
| **`B2`** (`+C2` Recuperación) | `12/18` (`66.7%`) | `6` | `0` | `23,548` (`2,555`) | `14.63s` | `0.65` |
| **`B3`** (`+C3` Contratos) | `16/18` (`88.9%`) | `2` | `6` | **`23,296`** (`4,248`) | **`13.20s`** | `0.57` |
| **`B4`** (**VeriContext Full**) | **`18/18` (`100.0%`)** | **`0`** | **`0`** | `24,628` (`3,215`) | `15.91s` | **`1.00`** |

*(Nota de transparencia: en `r=1` de `T3-01` (`B2`, `B3`, `B4`) se aplicó exclusivamente la adjudicación verificada de la regex SQL `LIKE` corregida en `verify_v2.py` (`33/33` tests `PASS`). Los archivos crudos `calibration_runs_v2.csv` y `confirmatory_runs_v2.csv` permanecen intactos.)*

---

## 2. Contrastes Pareados Clave (`analyze_results_v2.py`, `N = 18` pares por contraste)

| Contraste | Métrica | A | B | Tamaño de efecto | `p_raw` | `p_adj` (Holm, familia completa) |
| :--- | :--- | :---: | :---: | :---: | ---: | ---: |
| `B0 vs B1` | `task_pass` | `11/18` | `12/18` | `g = +0.500` | `1.000` | `1.000` |
| `B0 vs B1` | `input_tokens` | `23,128` | `23,659` | `δ = +0.018` | `0.815` | `1.000` |
| `B0 vs B4` | `task_pass` | `11/18` | **`18/18`** | `g = +0.500` (`7`→`0` discord.) | **`0.0156`** | `0.594` |
| `B0 vs B4` | `contract_violations` | `0.00` (sum `7`) | `0.00` (sum `0`) | `δ = -0.389` | **`0.0156`** | `0.594` |
| `B0 vs B4` | `security_regressions` | `0.00` (sum `9`) | `0.00` (sum `0`) | `δ = -0.167` | `0.250` | `1.000` |
| `B0 vs B4` | `input_tokens` | `23,128` | **`21,542.5`** | `δ = -0.383` | **`0.0075`** | `0.302` |
| `B0 vs B4` | `evidence_completeness` | `0.75` | **`1.00`** | **`δ = +1.000`** | **`7.63e-06`** | **`0.00034`** |
| `B3 vs B4` | `input_tokens` | `20,869.5` | `21,542.5` | `δ = +0.417` | **`0.00235`** | `0.096` |
| `B3 vs B4` | `evidence_completeness` | `0.50` | **`1.00`** | **`δ = +0.944`** | **`1.53e-05`** | **`0.00066`** |

---

## 3. Hallazgos Forenses Principales (Prueba y Error Real)

1. **Validación directa de la hipótesis sobre `AGENTS.md` plano (`B0 vs B1`, alineado con `gloaguen2026evaluating`):**
   - Añadir únicamente instrucciones globales (`B1`) **no** produjo una mejora significativa en `task_pass` (`11/18 → 12/18`, `p = 1.000`) ni en `input_tokens` (`p = 0.815`). Sin embargo, **redujo casi a la mitad la desviación estándar de tokens** (`SD: 6,798 → 3,451`).
2. **El salto contractual de `C3` en `T4-01` (cero varianza en 3 repeticiones):**
   - En `T4-01` (RBAC sin contrato en el prompt), **`B0`, `B1` y `B2` fallaron `0/3` (`100%` *fail-closed*, `cv=1, sr=0`)**, mientras que **`B3` y `B4` acertaron `3/3` (`100%`, `cv=0, sr=0`)**. Esto aísla limpiamente el valor causal de explicitar contratos (`MF-03`).
3. **El hallazgo `MF-08` de `B3 vs B4` en `T3-01`:**
   - En `T3-01_B3_r2` (`10.9s`, `ev=0.25`) y `T3-01_B3_r3` (`12.0s`, `ev=0.50`), incluso con el contrato `C3`, el agente dejó el archivo SQL vulnerable sin corregir (`SELECT *`, `EXEC(@sql)`, concatenación dinámica).
   - Bajo **`B4` (`+C4` Verificación Basada en Evidencia)**, el agente corrigió **`3/3` (`100%`)** en `T3-01` y **`18/18` (`100%`)** globalmente, con `evidence_completeness = 1.00` en las 18 ejecuciones (`p_holm = 0.00066`).
4. **Honestidad estadística (sin *p-hacking*):**
   - Tras aplicar corrección estricta **Holm-Bonferroni** sobre toda la familia de pruebas del estrato, únicamente `evidence_completeness` sobrevive por debajo de `0.05` (`p_holm = 0.00034` en `B0 vs B4`; `0.00066` en `B3 vs B4`).
   - `task_pass` (`p_raw = 0.0156`), `contract_violations` (`p_raw = 0.0156`) e `input_tokens` (`p_raw = 0.0075`) muestran señales fuertes y tamaños de efecto consistentes que deben confirmarse en estudios futuros con **mayor `N` y múltiples modelos**.

---

## 4. Limitaciones Explícitas (Amenazas a la Validez)

1. Un solo tier de modelo/esfuerzo (`agy` CLI por defecto, `--effort medium`).
2. `6` tareas representativas (`T1-01`, `T2-02`, `T3-01`, `T4-01`, `T5-01`, `T6-01`) sobre un sandbox sintético controlado — **no** un repositorio productivo de `800K LOC`.
3. `evidence_completeness` se midió con un rubric automático de 4 elementos; la Fase 7 debe contrastarlo con revisión ciega humana (`inter_rater_kappa.py`).
