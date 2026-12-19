# Sistematización de Ingeniería de Contexto (v1.0)

> Marco estructurado que formaliza **qué contexto entra, cuándo entra, cuánto presupuesto consume y qué modo de falla previene** al operar agentes de IA sobre sistemas institucionales de gran escala (`+800K` LOC).

Este documento complementa [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md) (evaluación empírica) y [`templates/AGENTS.template.md`](./templates/AGENTS.template.md) (plantilla operativa), transformando la experiencia práctica en una **sistematización replicable** alineada con enfoques de *Systematization of Knowledge (SoK)* y *Design Science*.

---

## 1. Taxonomía de las 4 Capas de Contexto

| Capa | Tipo de Conocimiento | Cuándo se carga | Presupuesto objetivo | Artefacto representativo |
| :--- | :--- | :--- | :--- | :--- |
| **C1 · Constitucional** | Reglas invariantes del repo, límites de seguridad, entorno (`OS/shell`), exclusiones y estilo de reporte. | Siempre (inicio de sesión). | Bajo y compacto (`~200–350` líneas). | `AGENTS.md` |
| **C2 · Modular (On-Demand)** | Estándares especializados por dominio (framework, accesibilidad, diseño, seguridad). | **Solo** cuando la tarea toca ese dominio. | Medio y selectivo (1 skill a la vez). | `.agents/skills/<dominio>/SKILL.md` |
| **C3 · Estructural y Contratos** | Rutas reales, símbolos, esquemas de BD, procedimientos almacenados y dependencias entre módulos. | Previo a proponer cambios, vía búsqueda acotada. | Quirúrgico (rango exacto de líneas). | `git grep`, `rg`, mapas SQL de solo lectura |
| **C4 · Evidencia y Verificación** | Pruebas unitarias/E2E, validaciones estáticas, revisión de seguridad y resumen de `git diff`. | Al finalizar la edición. | Recortado (errores/resumen, nunca volcados enteros). | Scripts de test, checklist de seguridad |

**Principio rector:** *La calidad del agente no escala linealmente con el tamaño de la ventana de contexto, sino con la **relación señal/ruido** de la información inyectada en cada paso.*

---

## 2. Ciclo de Vida de una Sesión Agéntica Gobernada

```mermaid
flowchart LR
    F1["1. Clasificar<br/>Capas afectadas<br/>(UI/API/SQL/Seg)"] --> F2["2. Localizar<br/>Búsqueda acotada<br/>(git grep / rg)"]
    F2 --> F3["3. Leer por rangos<br/>Solo líneas clave<br/>(si ≥1.000 LOC)"]
    F3 --> F4["4. Editar mínimo<br/>Seguir patrón local<br/>Sin tocar ajenos"]
    F4 --> F5["5. Verificar<br/>Pruebas dirigidas +<br/>checklist seguridad"]
    F5 --> F6["6. Reportar<br/>Archivos, comandos,<br/>riesgos pendientes"]
```

| Fase | Entrada esperada | Salida verificable |
| :--- | :--- | :--- |
| **1. Clasificar** | Solicitud del usuario + `AGENTS.md`. | Lista explícita de capas impactadas y skills aplicables. |
| **2. Localizar** | Términos/símbolos clave excluyendo carpetas generadas. | Rutas exactas y números de línea dentro de código fuente. |
| **3. Leer por rangos** | Rangos de línea alrededor de la coincidencia. | Comprensión del contrato sin saturar el contexto. |
| **4. Editar mínimo** | Patrón local verificado + reglas de seguridad. | Diff acotado únicamente a archivos necesarios. |
| **5. Verificar** | Comandos puntuales del área modificada. | Estado de pruebas/sintaxis + checklist de seguridad revisado. |
| **6. Reportar** | Resultados reales de ejecución. | Cambios hechos, verificaciones ejecutadas y qué no pudo validarse. |

---

## 3. Matriz de Decisión: Contexto por Tipo de Tarea

| Tipo de tarea | C1 (`AGENTS.md`) | C2 (Skill) | C3 (Contratos) | C4 (Verificación) | Riesgo principal |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Ajuste UI / estilos** | Sí | `frontend-design` / `accessibility` | Template + TS del componente | Revisión visual + contraste/ARIA | Romper estilos o accesibilidad. |
| **Componente masivo (`>3K` LOC)** | Sí | Framework del área | Lectura estricta por rangos | Revisión de diff + pruebas puntuales | Desbordamiento de tokens / regresión. |
| **Replicación multi-archivo** | Sí | Según dominio | Comparación de diferencias | Confirmación explícita en todos | *Drift* (olvidar 1 o más copias). |
| **Endpoint REST / servicio** | Sí | N/A o seguridad | Router + controller + model | Tests E2E / validación de entradas | Falta de autorización en servidor. |
| **SQL / Stored Procedure** | Sí | N/A o datos | Definición exacta + parámetros | Revisión de parametrización y tipos | Alucinación de columnas / SQL injection. |
| **Seguridad / RBAC / archivos** | Sí | Seguridad obligatoria | Guards + middleware + backend | Checklist completo de seguridad | Confiar solo en ocultamiento en UI. |

---

## 4. Catálogo de Modos de Falla y Contramedidas

| Código | Modo de falla observado | Síntoma típico | Contramedida sistematizada | Métrica asociada (`RESEARCH_PROTOCOL.md`) |
| :--- | :--- | :--- | :--- | :--- |
| **MF-01** | Desbordamiento de contexto | El agente olvida instrucciones previas al leer archivos de 4K–13K líneas. | Umbral de lectura parcial (`>=1.000` líneas). | `input_tokens`, `turns` |
| **MF-02** | Contaminación por build | Búsquedas devuelven miles de coincidencias en `dist/`, `.angular/` o `node_modules/`. | Regla explícita de búsqueda solo en código fuente y exclusión de salidas. | `input_tokens`, `wall_time_sec` |
| **MF-03** | Alucinación de contratos | Inventa columnas, rutas, endpoints o procedimientos almacenados. | Lectura previa obligatoria del esquema/contrato con `SELECT TOP 20` o grep. | `hallucinated_refs` |
| **MF-04** | Deriva de alcance (*scope creep*) | Modifica archivos no relacionados o revierte trabajo previo. | Mandato de cambio mínimo y prohibición de tocar archivos ajenos. | `out_of_scope_files` |
| **MF-05** | Desalineación en duplicados | Aplica un arreglo en 1 módulo e ignora sus variantes casi idénticas. | Inventario explícito de familias de archivos similares. | `task_pass` |
| **MF-06** | Saturación por terminal | Volcados completos de logs, `git diff` o recordsets llenan la ventana. | Salidas recortadas (`--oneline -20`, `--stat`, redirección `_tmp_out.*`). | `input_tokens`, `output_tokens` |
| **MF-07** | Omisión de seguridad en servidor | Valida solo en frontend, concatena SQL o expone stack traces. | Checklist mínimo obligatorio para zonas sensibles. | `security_violations` |
| **MF-08** | Afirmación no verificada | Declara "listo/funciona" sin haber ejecutado comprobación real. | Reporte obligatorio distinguiendo qué se verificó y qué no. | `task_pass` |

---

## 5. Modelo de Madurez de Ingeniería de Contexto

Cualquier equipo o institución puede autoevaluarse con esta escala:

- **Nivel 0 — Ad-hoc:** prompting libre sin reglas, lecturas completas de archivos y revisión informal.
- **Nivel 1 — Documentado:** existe un `AGENTS.md` básico con stack, comandos y prohibiciones generales.
- **Nivel 2 — Gobernado (Estándar IA-Agent):** lectura por rangos (`>=1.000` LOC), inventario de archivos masivos/duplicados, skills bajo demanda y checklist de seguridad obligatorio.
- **Nivel 3 — Empíricamente Auditado:** Nivel 2 + banco de tareas reproducible, registro `results/runs.csv`, análisis estadístico pareado y actualización continua de reglas basada en evidencia.

---

## 6. Trazabilidad hacia el Estudio Q1/Q2

| Pregunta de Investigación | Capas / Contramedidas evaluadas | Evidencia esperada |
| :--- | :--- | :--- |
| **RQ1 (Eficiencia)** | C1 + C3 (`MF-01`, `MF-02`, `MF-06`) | Reducción estadísticamente significativa en tokens y turnos (Wilcoxon). |
| **RQ2 (Exactitud y alcance)** | C1 + C2 + C3 (`MF-03`, `MF-04`, `MF-05`, `MF-08`) | Mayor `task_pass` (McNemar) y menor `hallucinated_refs` / `out_of_scope_files`. |
| **RQ3 (Seguridad)** | C1 + C4 (`MF-07`) | Reducción en `security_violations` en tareas de acceso, APIs y SQL. |
| **RQ4 (Transferibilidad)** | C1–C4 aplicados a ≥2 modelos distintos | Consistencia de la mejora entre modelos rápidos y de razonamiento profundo. |

---

## Nota de Privacidad

Esta sistematización describe únicamente **patrones arquitectónicos, reglas de gobernanza y métricas metodológicas**. No incluye código fuente privado, credenciales, esquemas confidenciales ni datos personales institucionales.
