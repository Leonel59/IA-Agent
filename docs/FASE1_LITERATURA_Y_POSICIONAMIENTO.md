# Fase 1 · Revisión de Literatura, Brecha Científica y Posicionamiento VeriContext

> **Estado:** Completada (Fase 1).  
> **Fecha:** 2026-12-31  
> **Artefacto bibliográfico asociado:** [`paper/references.bib`](../paper/references.bib) (`31` referencias verificadas: `26` base + `5` nuevas de contexto/contratos/regresión/fiabilidad).

---

## 1. Pregunta Central de la Revisión

> *¿Qué problema de gobernanza contextual permanece insuficientemente resuelto en los enfoques existentes para agentes de programación, y qué evidencia permite evaluar si VeriContext lo aborda de manera diferenciable?*

VeriContext **no** reclama haber inventado la ingeniería de contexto, la recuperación aumentada (RAG), los contratos de software ni las pruebas de regresión. Su posicionamiento se construye demostrando explícitamente qué es **nuevo**, qué es **integración** y qué es **adaptación**.

---

## 2. Síntesis Crítica por Línea de Investigación

1. **Degradación de contexto largo (`liu2024lost`):** Los modelos pierden capacidad de recuperación de detalles críticos en medio de contextos extensos (*lost in the middle*). Esto justifica no volcar repositorios ni logs completos, pero no resuelve por sí solo qué fuente tiene *autoridad* ni qué contrato debe preservarse.
2. **Archivos de instrucciones de repositorio y *Context Engineering* (`mohsenimofidi2025context`, `gloaguen2026evaluating`):**
   - `mohsenimofidi2025context` (arXiv:2510.21413) mapea cómo los proyectos OSS adoptan `AGENTS.md`, `CLAUDE.md` e instrucciones de herramientas, mostrando gran heterogeneidad entre reglas descriptivas y prohibitivas.
   - `gloaguen2026evaluating` (arXiv:2602.11988) evalúa empíricamente `AGENTS.md` y encuentra un resultado decisivo: **los resúmenes genéricos de repositorio no mejoran de forma confiable la tasa de éxito y aumentan el costo de inferencia en más de 20 %**, aunque los agentes sí siguen instrucciones operativas explícitas.
   - **Implicación directa para VeriContext:** Justifica no asumir que `AGENTS.md` siempre ayuda, justifica formular hipótesis **no sesgadas** y obliga a realizar **ablación por componentes (`B0–B4`)** para medir trade-offs de eficiencia y confiabilidad.
3. **Recuperación contextual y agentes de repositorio (`lewis2020rag`, `zhang2023repocoder`, `bairi2023codeplan`, `yang2024sweagent`, `zhang2024autocoderover`, `wang2024openhands`, `xia2024agentless`):**
   - *RepoCoder* y *CodePlan* optimizan recuperación iterativa y planificación de cambios multi-archivo; *SWE-agent*, *AutoCodeRover* y *OpenHands* diseñan interfaces agente-computadora y flujos autónomos; *Agentless* muestra que pipelines simples pueden competir con agentes complejos en ciertos benchmarks.
   - **Brecha:** Estos enfoques priorizan la resolución funcional medida por suites existentes (*SWE-bench*, *RepoBench*), con cobertura limitada sobre **vigencia/autoridad de fuentes contradictorias**, **contratos transversales UI–API–SQL–RBAC** y **trazabilidad auditable de decisiones**.
4. **Ingeniería basada en contratos (`meyer1992contract`):** *Design by Contract* formaliza precondiciones, postcondiciones e invariantes. VeriContext adapta este principio al mantenimiento asistido por agentes para preservar contratos ejecutables (firmas, APIs, esquemas SQL, enumeraciones RBAC como `'ADMIN'`).
5. **Pruebas de regresión y seguridad en código asistido por IA (`yoo2012regression`, `pearce2022asleep`, `perry2023users`, `klemmer2024using`, `cotroneo2024poisoning`):** La literatura demuestra que la asistencia por IA introduce vulnerabilidades y exceso de confianza, mientras que las pruebas de regresión requieren selección y trazabilidad. En agentes de mantenimiento, compilar o pasar un test aislado no descarta regresiones fuera de cobertura.
6. **Evaluación empírica y fiabilidad de taxonomías (`kitchenham2002preliminary`, `runeson2009guidelines`, `wohlin2012experimentation`, `arcuri2011practical`, `cohen1960coefficient`):** Establecen el estándar de comparación estadística no paramétrica/pareada, validez y acuerdo inter-evaluador (Cohen's κ) para clasificar errores sin sesgo del investigador.

---

## 3. Matriz Comparativa del Estado del Arte

| Dimensión | *RepoCoder* / RAG (`lewis2020rag`, `zhang2023repocoder`) | *SWE-agent* / *OpenHands* (`yang2024sweagent`, `wang2024openhands`) | *Agentless* / *AutoCodeRover* (`xia2024agentless`, `zhang2024autocoderover`) | *CodePlan* (`bairi2023codeplan`) | Estudios `AGENTS.md` (`mohsenimofidi2025context`, `gloaguen2026evaluating`) | **VeriContext (propuesto)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gestión de instrucciones** | Implícita (prompt) | Interfaz ACI / prompts | Pipeline fijo | Planificación por grafo | Sí (archivos `AGENTS.md` / configs) | **Modelo explícito de autoridad y precedencia (`C1`)** |
| **Recuperación contextual** | Similitud iterativa | Búsqueda en shell/AST | Localización jerárquica | Dependencias estáticas | N/A o estática en archivo | **Recuperación modular bajo demanda orientada a tarea (`C2`)** |
| **Vigencia y autoridad de fuentes** | No modelada | No modelada | No modelada | Parcial (estado actual del AST) | Riesgo de obsolescencia identificado | **Reglas explícitas de vigencia y conflicto (`C1` + `T6`)** |
| **Integridad de contratos (API/SQL/RBAC)** | No explícita | Indirecta vía tests | Indirecta vía tests | Contratos sintácticos/dependencias | No modelada | **Verificación explícita de contratos e invariantes (`C3`)** |
| **Verificación independiente** | N/A (compleción) | Tests del benchmark | Tests del benchmark | Compilación / checks | Tests de SWE-bench | **Evidencia verificable y alcance separado de seguridad (`C4`)** |
| **Trazabilidad de decisiones** | Baja | Logs de acciones | Baja-media | Grafo de edición | Parcial | **Dimensión transversal de evaluación y trazabilidad** |
| **Evaluación por ablación** | Parcial | Parcial | Comparativa de fases | Parcial | Sí (con vs. sin archivo) | **Ablación factorial `B0–B4` + métricas multidimensionales** |

---

## 4. Clasificación Explícita de Novedad (Gate de Fase 1)

| Aporte reivindicado por VeriContext | Tipo de contribución | Justificación frente a literatura previa |
| :--- | :---: | :--- |
| **Modelo explícito de autoridad, prioridad y vigencia contextual (`C1`)** | **Nuevo / Adaptación** | Extiende `AGENTS.md` (`mohsenimofidi2025context`, `gloaguen2026evaluating`) pasando de instrucciones planas a jerarquía normativa verificable frente a contradicciones (`T6`). |
| **Integración de *Design by Contract* (`C3`) en flujos agénticos de mantenimiento** | **Adaptación** | Adapta principios de `meyer1992contract` a contratos heterogéneos (UI–API–SQL–RBAC) y separa *violación contractual* de *bypass de seguridad*. |
| **Arquitectura de cuatro capas + dimensión transversal de trazabilidad** | **Integración** | Combina gestión de instrucciones, recuperación modular, preservación de contratos y verificación independiente en un marco unificado evaluable. |
| **Taxonomía operacional `MF-01`–`MF-08` validada por acuerdo inter-evaluador** | **Nuevo (pendiente de validación en Fase 7)** | Operacionaliza fallos recurrentes con criterios de clasificación y protocolo Cohen's κ (`cohen1960coefficient`). |
| **Diseño experimental de ablación `B0–B4` multidimensional con benchmark `T1–T6`** | **Integración metodológica** | Integra guías empíricas (`wohlin2012experimentation`, `arcuri2011practical`) y la advertencia de costos/ineficacia de `gloaguen2026evaluating` en un protocolo reproducible. |

> **Conclusión de honestidad científica:** La novedad de VeriContext **no** radica en inventar piezas aisladas, sino en (a) formalizar la **gobernanza verificable de contexto** (autoridad, vigencia y contratos) como problema científico, (b) separar dimensiones que los benchmarks suelen colapsar (éxito funcional vs. contrato vs. seguridad vs. costo) y (c) evaluar empíricamente **cuándo cada capa ayuda, falla o añade sobrecosto**.

---

## 5. Preguntas de Investigación (`RQ1–RQ4`) e Hipótesis Comprobables (`H1–H4`)

### Preguntas de Investigación
- **RQ1 — Context Governance Effectiveness:** ¿En qué medida la gobernanza estructurada del contexto modifica la capacidad de los agentes de programación para completar tareas de mantenimiento en sistemas de software complejos?
- **RQ2 — Contract and Dependency Integrity:** ¿En qué medida la recuperación y preservación explícita de contratos y dependencias altera la frecuencia de modificaciones incompatibles y regresiones funcionales?
- **RQ3 — Evidence-Based Reliability:** ¿En qué medida la verificación basada en evidencia modifica la detección de errores, la trazabilidad y la reproducibilidad de las intervenciones realizadas por agentes de programación?
- **RQ4 — Efficiency and Trade-offs:** ¿Qué compromisos existen entre confiabilidad, consumo de recursos (tokens/costo), latencia y complejidad operacional al introducir diferentes mecanismos de gobernanza del contexto?

### Hipótesis Comprobables (formuladas sin sesgo de dirección favorable)
- **H1 (Asociada a RQ1):** Las configuraciones con gobernanza contextual (`B1–B4`) presentan una tasa de cumplimiento funcional **diferente** (bilateral) a la del baseline (`B0`). *Justificación:* `gloaguen2026evaluating` advierte que el contexto adicional puede no mejorar —e incluso perjudicar— el desempeño si introduce ruido o sobrecarga.
- **H2 (Asociada a RQ2):** La incorporación explícita de integridad de contratos y dependencias (`B3–B4`) **modifica** la tasa de violaciones contractuales frente a configuraciones sin dicha capa (`B0–B2`). *Justificación:* `meyer1992contract` y el incidente exploratorio RBAC (`T5-01`) sugieren que la falta de contratos explícitos genera fallos incluso cuando el agente sigue reglas de seguridad.
- **H3 (Asociada a RQ3):** La verificación basada en evidencia (`B4`) **modifica** la tasa de detección de modificaciones incorrectas y la completitud de evidencia trazable frente a `B0–B3`. *Justificación:* `pearce2022asleep` y `perry2023users` muestran exceso de confianza sobre código no verificado.
- **H4 (Asociada a RQ4):** La arquitectura completa (`B4`) presenta **compromisos medibles** en consumo de tokens, latencia o costo respecto a configuraciones más ligeras (`B0–B3`). *Justificación:* `gloaguen2026evaluating` reporta incrementos >20 % en costo de inferencia con archivos de contexto extensos.

*(Nota: Las hipótesis se contrastarán de forma bilateral con α = 0.05 y corrección por comparaciones múltiples; resultados nulos, negativos o mixtos se reportarán íntegramente.)*

---

## Verificación de Gate · Fase 1

- [x] Enfoques existentes revisados y contrastados con citas verificadas en `paper/references.bib`.
- [x] Matriz comparativa de 7 dimensiones construida (`instrucciones`, `recuperación`, `autoridad/vigencia`, `contratos`, `verificación`, `trazabilidad`, `ablación`).
- [x] Cada aporte de VeriContext clasificado explícitamente como **Nuevo**, **Integración** o **Adaptación**.
- [x] `RQ1–RQ4` e hipótesis bilaterales `H1–H4` fijadas sin sesgo de dirección favorable.
