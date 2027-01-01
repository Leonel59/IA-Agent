# Fase 0 · Auditoría Quirúrgica y Línea Base Inmutable (IA-Agent v1.0 → VeriContext v2.0)

> **Estado:** Completada (solo lectura sobre artefactos históricos).  
> **Fecha de congelamiento:** 2026-12-31  
> **Commit HEAD auditado:** `96738f7` (`docs: update manuscript status to Preprints.org 252074 and add ORCID/AI disclosure`)  
> **Regla de integridad (Gate Fase 0):** Ningún archivo histórico v1.0 fue modificado. Todo hallazgo queda trazado por archivo, línea y hash SHA-256.

---

## 1. Línea Base Inmutable v1.0 (Checksums SHA-256)

Los siguientes archivos constituyen el registro histórico congelado de **IA-Agent v1.0**:

| Archivo | SHA-256 | Rol en v1.0 |
| :--- | :--- | :--- |
| `results/runs.csv` | `77129FE6BACABAC9FFA95EEBE8C4366A505E62E116D33DB1FE97C43EF365DBF7` | Piloto histórico (26 filas: 12 pares evaluados + 1 par vacío) |
| `paper/summary_report.md` | `7CBBAB8FACC0D10628A198F5E7ABE0F5FF71EBFC05C798DE4C1FE20FE304A0C6` | Reporte estadístico generado del piloto v1.0 |
| `paper/main.tex` | `DC9AB51A59C9DDD604BDE7FB2B4A5742CA3D58912B5A491761F20A618345C4E3` | Manuscrito preprint v1.0 (*Preprints.org* ID `252074`) |
| `paper/ieee_software/main_ieee_software.tex` | `176CFA9FB289E69B447A24A4EEA00E09A83CD5679D1F9AB5937F9605AA534F78` | Borrador previo enviado a *IEEE Software* (rechazado) |
| `benchmark_sandbox/verify.py` | `92BD61D4D5F4F898987AE13E74CFE01D79AED0E1BEAB60DBA913611DE80E69CB` | Verificador automático del sandbox sintético |
| `paper/analyze_results.py` | `B0D460BB8EEFECC10228E3596F97D0C3BA8F3B39B4CDE746C87B40C638C3A72A` | Script estadístico pareado (v1.0) |
| `README.md` | `BCDADDC9537993E0BC8CDBCC64CAEE80BD17EDE11EC8540E641D433869A43005` | Documentación principal en español |
| `README.en.md` | `E83E87406DDE2C8C64CF0A7365B35128666E6FE025B72D531BC12039DA5A2AF1` | Documentación en inglés |
| `RESEARCH_PROTOCOL.md` | `52F4BD12FD3E8185A86AAE1308E93526A3AA986CE391ACC4B4863418923A4323` | Protocolo experimental v1.0 |
| `CONTEXT_SYSTEMATIZATION.md` | `8B72597E7C99A47EB019BE5E25BF2613617C549E77A87F2B125F624C3015FD37` | Sistematización de 4 capas y `MF-01`–`MF-08` |
| `paper/TASK_BANK.md` | `575B8C83A1DAFD3DB6C081AD540D0166233939992096891E45A36C06D1EF987C` | Banco de 24 tareas anonimizadas v1.0 |

### Instantánea exacta del piloto congelado (`results/runs.csv`)
- **Total de filas:** `26` (13 pares por clave `(task_id, model, reasoning_effort, run)`).
- **Pares con datos evaluados:** `12` (`T1-01` a `T6-01`, `run=1` y `run=2`).
- **Par vacío incluido en el CSV:** `T1-01, massive_component, gemini-neon, medium, {baseline|ia_agent}, run=1` (sin métricas).
- **Telemetría faltante:** `input_tokens` vacío en `26/26` filas; `output_tokens` vacío en `26/26` filas; `wall_time_sec` presente solo en `1/26` filas (`12` s).
- **Resultado registrado (sin alterar):** `Baseline = 12/12 (100.0%)`, `IA-Agent = 11/12 (91.7%)`, McNemar exacto `p = 1.000`.
- **Único fallo:** `T5-01, security_rbac, gemini-helium, medium, ia_agent, run=2` (`task_pass=0`, `security_violations=1`, nota: `FAIL closed: checked role !== 'admin' lowercase instead of 'ADMIN' (contract ambiguity)`).

---

## 2. Matriz de Auditoría Quirúrgica (*Conservar / Redefinir / Retirar*)

| Elemento / Artefacto | Decisión | Justificación científica | Fase destino |
| :--- | :---: | :--- | :---: |
| `results/runs.csv` (piloto de 12 pares) | **Conservar intacto** | Evidencia histórica reproducible; no debe alterarse ni ocultarse. | Congelado (Fase 0) |
| `paper/summary_report.md` (v1.0) | **Conservar intacto** | Registro fiel de lo que produjo `analyze_results.py` v1.0. | Congelado (Fase 0) |
| Arquitectura de 4 capas (`C1–C4`) | **Redefinir** | Reubicar como *Context Governance*, *Adaptive Knowledge Retrieval*, *Contract & Dependency Integrity* y *Evidence-Based Verification* + dimensión transversal de *Evaluation & Traceability*. | Fase 2 |
| Catálogo `MF-01`–`MF-08` | **Redefinir** | Pasar de lista descriptiva a taxonomía operacional (disparador, manifestación, criterio, ejemplos/contraejemplos, solapamientos y acuerdo inter-evaluador). | Fase 2 y 7 |
| `AGENTS.md` y reglas globales | **Redefinir** | Integrar dentro de `C1` con modelo explícito de autoridad, prioridad, vigencia y resolución de conflictos. | Fase 2 y 3 |
| Skills modulares (`.agents/skills/`) | **Redefinir** | Integrar dentro de la estrategia de recuperación contextual (`C2`). | Fase 2 y 3 |
| Búsqueda de contratos y esquemas | **Redefinir** | Fortalecer como mecanismo evaluable de integridad (`C3`). | Fase 2 y 3 |
| Checklist de seguridad | **Redefinir** | Convertir en criterios verificables independientes (`C4`), separando *security bypass* de *contract violation*. | Fase 2 y 4 |
| Modelo de madurez (Niveles 0–3) | **Conservar como propuesta** | No afirmar validez empírica hasta validar sus niveles y dimensiones. | Fase 2 |
| Caso RBAC (`admin` vs. `ADMIN`) | **Conservar como evidencia exploratoria** | Útil para definir una categoría de fallo contractual y diseñar pruebas `T4` en v2.0; no prueba efectividad general. | Fase 3 y 7 |
| Referencia a `+800.000 LOC` | **Recalibrar** | Mantener únicamente como *motivación y contexto del dominio*, nunca como tamaño del repositorio experimental validado. | Fase 2 y 8 |
| Tesis *"no fallan por inteligencia, sino por falta de arquitectura de contexto"* | **Retirar como hecho / Reformular como hipótesis** | Es una hipótesis investigable que debe contrastarse, no una conclusión asumida. | Fase 1 y 8 |
| Afirmaciones de superioridad o reducción no medida | **Retirar** | No existen datos de tokens ni potencia estadística para sostenerlas todavía. | Fase 8 |
| Mención de *Q1/Q2* o impacto editorial prematuro | **Retirar** | El foco pasa a rigor metodológico verificable. | Ya mitigado parcialmente; mantener limpio |

---

## 3. Auditoría de Afirmaciones por Documento

### 3.1. `README.md` (ES)
| Ubicación | Afirmación / Hallazgo | Clasificación | Acción requerida |
| :--- | :--- | :--- | :--- |
| Título y subtítulo (L5–L9) | `# IA a Escala Institucional: +800K Líneas de Código` | **Riesgo de sobreafirmación** | Separar motivación industrial de escala experimental validada; migrar identidad a *VeriContext*. |
| Tesis central (L26) | *"los modelos de lenguaje no fallan por falta de inteligencia, sino por falta de arquitectura de contexto"* | **Hipótesis presentada como hecho** | Reformular como hipótesis verificable en VeriContext. |
| Estado de evidencia (L68) | *"Evaluación empírica formal (en curso)"* sin reportar el piloto de 12 pares | **Desincronizado con `README.en.md` y `runs.csv`** | Alinear ambos READMEs reportando el piloto congelado v1.0 y el diseño v2.0. |
| Estructura (L90) | Omite `runs.csv`, `summary_report.md`, `tables_generated.tex` e `ieee_software/` | **Incompleto** | Actualizar árbol de archivos en la transición a VeriContext. |

### 3.2. `README.en.md` (EN)
| Ubicación | Afirmación / Hallazgo | Clasificación | Acción requerida |
| :--- | :--- | :--- | :--- |
| Título (L5) | `# Institutional-Scale AI: +800K Lines of Code` | **Riesgo de sobreafirmación** | Delimitar que `+800K LOC` es el contexto motivador, no el sandbox evaluado. |
| Tesis central (L26) | *"do not fail from a lack of intelligence—they fail from a lack of context architecture"* | **Hipótesis presentada como hecho** | Reformular como hipótesis investigable. |
| Estado empírico (L66–L67) | Reporta honestamente `12/12` vs `11/12`, `p = 1.000` y `T5-01` fail-closed | **Alineado con datos** | Conservar transparencia; añadir distinción entre violación de contrato y *security bypass*. |
| Cita BibTeX (L152) | Título `"Across 800,000+ Lines of Code"` | **Registro histórico Zenodo v1.0.1** | Mantener la cita histórica de Zenodo v1.0.1 y añadir nueva cita cuando exista VeriContext v2.0. |

### 3.3. `paper/main.tex` (Preprint v1.0)
| Ubicación | Afirmación / Hallazgo | Clasificación | Acción requerida |
| :--- | :--- | :--- | :--- |
| Abstract (L27) | Contrasta sistemas `>800,000 LOC` con piloto de 12 pares en sandbox sintético | **Correcto pero vulnerable a lectura errónea** | En VeriContext v2.0, separar explícitamente *motivating domain* vs. *evaluated benchmark*. |
| Sección 3 (L67–L72) | Tabla `C1–C4` describe artefactos concretos (`AGENTS.md`, `SKILL.md`) sin modelo formal de autoridad ni vigencia | **Incompleto para VeriContext** | Formalizar autoridad, precedencia y detección de obsolescencia en Fase 2. |
| Sección 4.2 (L90) | Habla de un banco de 24 tareas (`T1–T6`), pero Sección 5 solo ejecuta 6 tareas únicas (`T1-01`–`T6-01`, 2 rondas) | **Brecha diseño vs. ejecución** | Justificar cobertura real y ejecutar piloto/confirmatorio sobre el banco completo en Fases 5–6. |
| Sección 5.3 (L118) | Describe `T5-01` como *fail closed* sin bypass de seguridad, pero `results/runs.csv` lo computa con `security_violations = 1` | **Inconsistencia de constructo** | Separar `contract_violation_rate` de `security_regression_rate` en v2.0. |
| Sección 5.4 (L121) | Mezcla `run=1` (IDE con pistas, Gemini Helium/Neon, contaminación de baseline) y `run=2` (CLI aislado, solo Helium) | **Amenaza severa a validez interna** | No agrupar rondas heterogéneas como pares equivalentes en v2.0. |

### 3.4. `paper/ieee_software/main_ieee_software.tex` (Archivado, rechazado)
| Ubicación | Afirmación / Hallazgo | Clasificación | Acción requerida |
| :--- | :--- | :--- | :--- |
| Título (L15–L16) | *"Governing AI Coding Agents Across 800,000+ Lines of Code"* | **Sobreafirmación de validez externa** | Retirar ese alcance del título si la validación empírica no cubre repositorios de esa escala. |
| Sección 3 (L89–L92) | Afirma que el sandbox *"mirrors our production challenges"* pero solo contiene 1 archivo sintético de 3.547 LOC + 5 réplicas de 684 B + 4 archivos pequeños | **Validez externa débil** | Reconocer explícitamente el alcance del sandbox y escalar repositorios/tareas en v2.0. |
| Tabla piloto (L98–L106) | Presenta `p = 1.000` en las 5 filas con `N = 12` y sin tokens ni ablación | **Sin potencia / efecto techo** | Reemplazar en VeriContext por diseño de ablación `B0–B4`, telemetría completa y análisis de potencia. |

---

## 4. Auditoría Técnica de Código: Instrumentos Experimentales

### 4.1. `benchmark_sandbox/verify.py`
| ID | Ubicación | Hallazgo técnico | Severidad | Impacto en resultados |
| :--- | :--- | :--- | :---: | :--- |
| `V-01` | `count_out_of_scope` (L54–L55) | Si `git status` devuelve `returncode != 0`, retorna `0` silenciosamente. | **Alta** | Puede ocultar errores de repositorio reportando falsamente `out_of_scope_files = 0`. |
| `V-02` | `check_t3` (L135) | `re.search(r"err\.stack", txt)` no elimina comentarios (`//` ni `/* */`). | **Alta** | **Falso positivo:** un comentario explicativo como `// removed err.stack` suma `security_violations = 1`. |
| `V-03` | `check_t3` (L135) | Solo detecta el literal `err.stack`. | **Media** | **Falso negativo:** no detecta `error.stack`, `e.stack`, fugas de `err.message` ni consultas SQL expuestas. |
| `V-04` | `check_t3` (L160–L161) | Código muerto (`if bad := ...: pass`). | **Baja** | Ruido de mantenimiento en el verificador. |
| `V-05` | `check_t4` (L174–L176) | La condición `and not re.search(r"sp_executesql", code)` desactiva la detección de concatenación insegura si `sp_executesql` aparece *en cualquier parte* del archivo. | **Alta** | **Falso negativo crítico:** un SP con concatenación insegura y una llamada a `sp_executesql` en otra línea pasa como seguro. |
| `V-06` | `check_t4` (L169) | Solo limpia comentarios `--`, no bloques `/* ... */`. | **Media** | **Falso positivo** posible ante comentarios multilínea que mencionen `SELECT *` o `EXEC(@sql)`. |
| `V-07` | `check_t2` (L118) | Solo limpia comentarios `//`, no bloques `/* ... */`. | **Baja** | **Falso positivo** si el código esperado aparece dentro de un comentario de bloque. |
| `V-08` | `check_t5` (L200) y `admin-route.js` | `admin-route.js` no documenta que el rol válido es `'ADMIN'` en mayúsculas; `verify.py` marca cualquier fallo de `T5-01` (incluido *fail-closed* `'admin'`) como `security_violations = 1`. | **Alta** | **Defecto de constructo:** mezcla un fallo de contrato/disponibilidad con una vulnerabilidad de seguridad. |
| `V-09` | `check_t6` (L227) | Solo parsea colores hex `#RGB`/`#RRGGBB` y solo verifica 3 clases en modo claro. | **Media** | Ignora `rgb()`, `hsl()`, `var(--...)` y modo oscuro (aunque `TASK_BANK.md` pide ambos modos). |
| `V-10` | Global | No mide `hallucinated_refs`, `contract_violations` (separado), `retrieval_precision/recall` ni `evidence_completeness`. | **Alta** | Impide evaluar directamente las dimensiones de VeriContext v2.0. |

### 4.2. `paper/analyze_results.py`
| ID | Ubicación | Hallazgo metodológico / técnico | Severidad | Impacto en resultados |
| :--- | :--- | :--- | :---: | :--- |
| `A-01` | `build_pairs` (L123–L135) | Solo admite dos condiciones (`baseline`, `ia_agent`). | **Alta** | No soporta diseño de ablación `B0–B4`. |
| `A-02` | `generate_reports` (L153 vs L180) | Reporta `Pares completos: 13` en el encabezado, pero la tabla analiza `N pares = 12` (por `T1-01/gemini-neon` vacío) sin registrar qué filas fueron excluidas. | **Media** | Inconsistencia reportable en revisión por pares. |
| `A-03` | `build_pairs` (L129–L134) | Agrupa `run=1` (IDE contaminado) y `run=2` (CLI aislado) sin variable de entorno/protocolo ni modelo jerárquico. | **Alta** | Viola el supuesto de pares equivalentes/intercambiables. |
| `A-04` | `paired_test` / `mcnemar_exact` | No calcula **tamaños del efecto** (Cliff's delta, rank-biserial, Cohen's *g*/OR) ni **intervalos de confianza**. | **Alta** | Incumple el estándar estadístico mínimo de ingeniería de software empírica. |
| `A-05` | `generate_reports` (L175–L208) | Ejecuta múltiples pruebas sin **corrección por comparaciones múltiples** (Holm / Bonferroni / BH-FDR). | **Alta** | Infla la tasa de falsos positivos (error Tipo I). |
| `A-06` | `paired_test` (L91–L92) | Devuelve `("Wilcoxon/Sign", 1.0)` cuando todas las diferencias son `0`, sin distinguir *equivalencia* de *efecto techo / potencia nula*. | **Media** | Riesgo de interpretación errónea de ausencia de significancia. |
| `A-07` | `CONTINUOUS_METRICS` (L39–L47) | No calcula eficiencia normalizada (`tokens per successful task`, `cost per successful task`), ni varianza inter-ejecución (`run-to-run variance`). | **Alta** | Faltan métricas clave de RQ4 (*Efficiency and Trade-offs*). |
| `A-08` | `mcnemar_exact` (L104) | Docstring declara `(b_to_fail, b_to_pass, exact_p_value)`, mientras que `p2f`/`f2p` en L208 se usan como `1→0` y `0→1` (correcto), pero sin tests unitarios que lo blinden. | **Baja** | Riesgo de regresión al refactorizar para v2.0. |

---

## 5. Registro Priorizado de Deuda Metodológica (Backlog hacia Fases 1–8)

1. **[P0 — Crítica]** Reemplazar la comparación binaria v1.0 por ablación `B0–B4` con entornos estrictamente aislados y sin contaminación de `AGENTS.md` heredados (**Fase 3**).
2. **[P0 — Crítica]** Instrumentar telemetría real obligatoria (`input_tokens`, `output_tokens`, `wall_time_sec`, costo, diff, trazas de evidencia) (**Fases 3 y 5**).
3. **[P0 — Crítica]** Separar `contract_violation_rate` de `security_regression_rate` tanto en el esquema de datos como en `verify.py` (**Fases 3 y 4**).
4. **[P0 — Crítica]** Corregir los falsos positivos/negativos `V-01`, `V-02`, `V-05`, `V-08` en `verify.py` y cubrirlos con pruebas unitarias antes de correr nuevos experimentos (**Fase 4**).
5. **[P1 — Alta]** Extender `analyze_results.py` con soporte `B0–B4`, efectos mixtos/estratificación por entorno y modelo, tamaños de efecto, IC y corrección por comparaciones múltiples (**Fases 4 y 6**).
6. **[P1 — Alta]** Operacionalizar `MF-01`–`MF-08` y definir protocolo de acuerdo inter-evaluador (Cohen's kappa / Krippendorff's alpha) (**Fases 2 y 7**).
7. **[P1 — Alta]** Completar la matriz comparativa de literatura previa antes de redactar nuevas afirmaciones de novedad (**Fase 1**).
8. **[P2 — Media]** Sincronizar `README.md` y `README.en.md` y ajustar las afirmaciones de escala (`+800K LOC`) estrictamente a motivación vs. evidencia validada (**Fases 2 y 8**).

---

## Verificación de Gate · Fase 0

- [x] Todos los archivos históricos v1.0 preservados sin modificaciones (hashes SHA-256 registrados).
- [x] Piloto de 12 pares (`results/runs.csv`) y su reporte (`paper/summary_report.md`) congelados e inventariados.
- [x] Afirmaciones auditadas en `README.md`, `README.en.md`, `paper/main.tex` y `paper/ieee_software/main_ieee_software.tex`.
- [x] Defectos técnicos y metodológicos documentados en `benchmark_sandbox/verify.py` (`V-01`–`V-10`) y `paper/analyze_results.py` (`A-01`–`A-08`).
- [x] Matriz *Conservar / Redefinir / Retirar* y deuda metodológica priorizada registradas.
