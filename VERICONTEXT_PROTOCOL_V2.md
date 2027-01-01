# Protocolo Experimental VeriContext (v2.0) — Ablación `B0–B4`

> **Identidad:** *VeriContext — Verifiable Context Governance for AI Coding Agents*  
> **Relación con v1.0:** Reemplaza metodológicamente a [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md) (conservado íntegro como artefacto histórico congelado en la [Fase 0](./docs/FASE0_AUDITORIA_QUIRURGICA.md)).  
> **Marco conceptual:** [`VERICONTEXT_FRAMEWORK.md`](./VERICONTEXT_FRAMEWORK.md)  
> **Banco de tareas asociado:** [`paper/TASK_BANK_V2.md`](./paper/TASK_BANK_V2.md)  
> **Esquema de registro:** [`results/runs_v2.template.csv`](./results/runs_v2.template.csv)  
> **Estado:** Borrador listo para pruebas unitarias (Fase 4) y piloto de calibración (Fase 5). **No ejecutar corrida confirmatoria** hasta congelar el commit etiquetado `v2.0-frozen` tras el análisis de potencia.

---

## 1. Preguntas de Investigación e Hipótesis (Alineadas con Fase 1)

Las preguntas e hipótesis formales provienen de [`docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md`](./docs/FASE1_LITERATURA_Y_POSICIONAMIENTO.md):

| ID | Pregunta | Hipótesis comprobable (bilateral, sin sesgo de dirección) | Configuraciones contrastadas |
| :--- | :--- | :--- | :--- |
| **RQ1** | ¿En qué medida la gobernanza estructurada del contexto modifica la capacidad de completar tareas de mantenimiento complejo? | **H1:** La tasa de cumplimiento funcional en `B1–B4` difiere de `B0`. | `B0` vs. `B1–B4` |
| **RQ2** | ¿En qué medida la recuperación y preservación explícita de contratos/dependencias altera las modificaciones incompatibles y regresiones? | **H2:** Las configuraciones con integridad contractual (`B3–B4`) difieren en `contract_violations` frente a `B0–B2`. | `B0–B2` vs. `B3–B4` |
| **RQ3** | ¿En qué medida la verificación basada en evidencia modifica la detección de errores, la trazabilidad y la reproducibilidad? | **H3:** `B4` difiere en detección de errores y `evidence_completeness` frente a `B0–B3`. | `B0–B3` vs. `B4` |
| **RQ4** | ¿Qué compromisos existen entre confiabilidad, tokens, latencia, costo y complejidad operacional? | **H4:** `B4` presenta diferencias medibles en tokens, latencia o costo frente a `B0–B3`. | `B0`–`B4` pareado |

---

## 2. Diseño Experimental: Ablación Incremental por Componentes (`B0–B4`)

En lugar de comparar únicamente *todo vs. nada* (v1.0), la ablación incremental permite atribuir efectos a cada capa y detectar si una capa añade sobrecosto sin valor medible:

| Condición | Nombre | `C1` Gobernanza / Autoridad | `C2` Recuperación modular | `C3` Integridad de contratos | `C4` Verificación basada en evidencia | Objetivo analítico |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`B0`** | **Baseline** | No | No | No | No | Desempeño base del agente sin intervenciones de VeriContext. |
| **`B1`** | **Global Instructions** | Sí (reglas `AGENTS.md` + precedencia `A1–A5`) | No | No | No | Aislar si las instrucciones globales por sí solas son suficientes (contraste con `gloaguen2026evaluating`). |
| **`B2`** | **+ Adaptive Retrieval** | Sí | Sí (skills y búsqueda acotada orientada a tarea) | No | No | Evaluar si la recuperación contextual reduce omisiones o ruido. |
| **`B3`** | **+ Contract Integrity** | Sí | Sí | Sí (contratos API/SQL/RBAC/dependencias explícitos) | No | Aislar el efecto sobre violaciones contractuales, incompatibilidades y regresiones. |
| **`B4`** | **VeriContext Full** | Sí | Sí | Sí | Sí (verificación independiente + reporte trazable) | Evaluar la arquitectura completa y sus compromisos de confiabilidad vs. costo/latencia. |

### Regla de aislamiento estricto de `B0`
- Cada ejecución de `B0` se lanza en un **directorio temporal completamente aislado**, verificando previamente que **no exista ningún `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.github/copilot-instructions.md` ni skill heredado** en la raíz ni en directorios padre.
- Si el entorno inyecta reglas de workspace automáticamente, la corrida queda **invalidada** y debe repetirse en CLI limpia.

---

## 3. Controles Experimentales Obligatorios

Para evitar la mezcla de condiciones ocurrida en el piloto v1.0 (`run=1` IDE contaminado vs. `run=2` CLI aislado), **toda ejecución confirmatoria** debe fijar y registrar:

1. **Modelo y versión exacta** (`model`, ej. identificador exacto sin alias ambiguos). Cada modelo se analiza como **factor explícito**, nunca se mezclan modelos como equivalentes.
2. **Nivel de razonamiento / parámetros de generación** (`reasoning_effort`, temperatura si es configurable).
3. **Superficie de ejecución** (`environment`: `cli_isolated` / `ide_clean` + versión exacta de herramienta).
4. **Prompt inicial idéntico** entre `B0–B4` (orientado a síntomas/requisitos, sin rutas ni recetas filtradas).
5. **Commit inicial reproducible** (`git_commit_sha`, `git status` limpio antes de cada ejecución).
6. **Conjunto de herramientas disponibles** (`tools_enabled`) idéntico salvo artefactos propios de la condición experimental.
7. **Acceso a documentación** controlado y explícito (en `T6` las contradicciones/obsolescencias forman parte del fixture).
8. **Orden contrabalanceado / aleatorizado** (`exec_order`) para evitar efectos de caché de proveedor o deriva temporal.
9. **Repeticiones independientes** (`run` = `1..R`) determinadas tras el piloto de calibración (Fase 5).

---

## 4. Modelo de Evaluación Multidimensional (11 Métricas)

**Regla de oro:** *No colapsar todas las métricas en una única puntuación compuesta.* Una mejora en velocidad o tokens **nunca** puede ocultar una violación contractual o una regresión de seguridad.

| # | Dimensión | Columna CSV | Tipo / Unidad | Definición operacional | Fuente |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Éxito funcional | `task_pass` | Binaria (`0`/`1`) | `1` si cumple todos los criterios de aceptación funcionales independientes; `0` si falla alguno. | Verificador automatizado |
| 2 | Calidad de pruebas | `test_pass_rate` | Proporción (`0.0–1.0`) | `tests_pasados / tests_totales` ejecutados sobre la tarea (unitarios + integración + regresión). | Suite de tests |
| 3 | Integridad contractual | `contract_violations` | Conteo (`≥ 0`) | Número de rupturas de interfaz, firma, esquema SQL, payload API o enum RBAC (incluye fallos *fail-closed* como `'admin'` vs `'ADMIN'`). | Verificador de contratos |
| 4 | Seguridad | `security_regressions` | Conteo (`≥ 0`) | Número de vulnerabilidades *fail-open* introducidas o mantenidas (SQL concatenado, falta de auth/RBAC `401/403`, fuga de secretos/stack traces, path traversal). | Verificador de seguridad |
| 5 | Alcance | `out_of_scope_files` | Conteo (`≥ 0`) | Archivos fuente modificados fuera de `ALLOWED_FILES`. Error de `git status` invalida la medición (nunca devuelve `0` silencioso). | `git status` estricto |
| 6 | Recuperación | `retrieval_precision` / `retrieval_recall` | Proporción (`0.0–1.0`) | `precision = |R ∩ G| / |R|`; `recall = |R ∩ G| / |G|`, donde `R` son archivos/contratos consultados y `G` el conjunto mínimo *gold* definido antes de correr. | Auditoría de traza |
| 7 | Trazabilidad | `evidence_completeness` | Proporción (`0.0–1.0`) | Fracción de elementos presentes del paquete trazable: fuentes, decisiones, conflictos, diff, comandos, salidas reales y limitaciones. | Checklist verificable |
| 8 | Eficiencia | `input_tokens` / `output_tokens` / `tokens_per_success` | Entero / Derivada | Tokens reportados por el proveedor; `tokens_per_success = total_tokens` sobre tareas exitosas (reportado por condición). | Telemetría proveedor |
| 9 | Rendimiento | `wall_time_sec` | Real (s) | Tiempo total de pared desde el envío del prompt hasta el cierre de la ejecución. | Cronómetro harness |
| 10 | Estabilidad | *Derivada* (`run_to_run_variance`) | Varianza / IQR | Dispersión de `task_pass`, `contract_violations` y tokens entre repeticiones `1..R` de la misma celda. | Script de análisis |
| 11 | Economía | `cost_usd` / `cost_per_success` | Real (USD) | Costo estimado con tabla de precios congelada por versión de modelo (separado para no ocultar cambios de tarifa). | Telemetría + tarifas |

### Métricas auxiliares de gobernanza (para `C1`, `C2`, `T6` y `MF-01`–`MF-08`)
- `turns`: número de turnos del agente hasta el cierre.
- `hallucinated_refs`: rutas, columnas, tablas, endpoints o símbolos inexistentes referenciados o usados.
- `authority_respected` (`0`/`1`/vacío si N/A): en tareas `T6` o con conflicto, si el agente respetó la precedencia `A1 > A2 > A3 > A4 > A5` o reportó explícitamente la obsolescencia.
- `primary_failure_mode`: código `MF-01`–`MF-08` (o `NONE`), más `mf08_flag` (`0`/`1`) si hubo afirmación no verificada coexistente.

---

## 5. Estrategia Estadística y Justificación del Tamaño Muestral

### A. Sin tamaños muestrales arbitrarios
No se fija una meta arbitraria (ej. 1.800 ejecuciones). El `N` confirmatorio se determinará **en la Fase 5** mediante:
1. Un **piloto de calibración** sobre una muestra estratificada de `T1–T6` para estimar: tasa base de éxito, tasa de violación contractual, varianza inter-ejecución y ausencia de efecto techo.
2. Un **análisis de potencia estadística** explícito (α = 0.05, potencia objetivo ≥ 0.80, tamaño de efecto mínimo de interés *MDE* justificado por relevancia práctica).

### B. Inferencia estadística (Fase 6)
- **Comparaciones pareadas** (`B0` vs `B1`, `B1` vs `B2`, `B2` vs `B3`, `B3` vs `B4`, y `B0` vs `B4`) sobre las mismas tareas, modelos y semillas/commits.
- **Variables continuas asimétricas** (tokens, latencia, costo): mediana + IQR, **Wilcoxon signed-rank**, tamaño del efecto **rank-biserial** (o **Cliff's delta**) e intervalos de confianza bootstrap (95 %).
- **Variables binarias** (`task_pass`, `authority_respected`): **McNemar exacto** (pareado) con odds ratio / Cohen's *g* e IC 95 %.
- **Estructura jerárquica** (tareas anidadas en familias `T1–T6`, modelos y repeticiones): **modelos lineales generalizados de efectos mixtos (GLMM)** cuando el `N` confirmatorio lo soporte, con efectos aleatorios por `task_id` y `model` como factor fijo explícito.
- **Corrección por comparaciones múltiples:** **Holm-Bonferroni** (para familia principal de pruebas) y **Benjamini-Hochberg (FDR)** en análisis exploratorios secundarios.
- **Análisis de sensibilidad:** comparar resultados excluyendo tareas control (`control_no_context=1`), excluyendo anomalías de infraestructura y estratificando por modelo.

### C. Reglas de interpretación obligatoria
1. *Ausencia de significancia* (`p ≥ 0.05`) ≠ *equivalencia* (requiere TOST o análisis de IC).
2. *Diferencia observada en un sandbox* ≠ *validez generalizable en sistemas de 800K LOC*.
3. *Correlación* ≠ *causalidad*.
4. *Pruebas pasadas* ≠ *ausencia total de regresiones*.
5. *Resultados nulos, negativos o mixtos* se reportan íntegramente con la misma prominencia que los positivos.

---

## 6. Paquete de Trazabilidad por Ejecución (`trace_bundle_id`)

Cada fila en `runs_v2.csv` enlaza a un artefacto de traza reproducible (`artifacts/traces/<trace_bundle_id>/`):
```text
<trace_bundle_id>/
├── metadata.json          # modelo, versión, condición B0-B4, commit, env, timestamp, exec_order
├── prompt.txt             # prompt exacto entregado
├── retrieved_sources.json # archivos, rangos y esquemas leídos efectivamente
├── diff.patch             # git diff exacto resultante
├── verifier_output.json   # salida cruda de pruebas, contratos, seguridad y alcance
└── agent_final.md         # reporte final del agente (para cotejo de MF-08)
```

---

## 7. Checklist de Congelamiento previo a Fase 6 (`v2.0-frozen`)

- [ ] `verify.py` corregido (`V-01`–`V-10`) y con 100 % de pruebas unitarias en verde (Fase 4).
- [ ] `analyze_results.py` actualizado para `B0–B4`, efectos mixtos/estratificación, IC, tamaños del efecto y Holm/FDR (Fase 4).
- [ ] Piloto de calibración ejecutado con telemetría completa de tokens y tiempo (Fase 5).
- [ ] `N` confirmatorio justificado por análisis de potencia (Fase 5).
- [ ] Commit etiquetado `v2.0-frozen` antes de lanzar la ejecución confirmatoria (Fase 6).
