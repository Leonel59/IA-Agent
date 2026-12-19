# Protocolo de Evaluación Empírica (v1.0)

> Diseño experimental reproducible para evaluar el impacto de la **Ingeniería de Contexto** (`AGENTS.md` + lectura quirúrgica + skills bajo demanda + checklist de seguridad) frente a un **baseline sin gobernanza** en el mantenimiento de sistemas institucionales de gran escala.

---

## 1. Preguntas de Investigación (RQs)

- **RQ1 (Eficiencia de contexto):** ¿En qué medida la Ingeniería de Contexto reduce el consumo de tokens (entrada/salida) y el número de turnos necesarios para completar tareas de mantenimiento en repositorios de gran escala (`>100K`–`800K` LOC)?
- **RQ2 (Exactitud y alcance):** ¿Mejora la tasa de resolución correcta a la primera pasada y reduce las alucinaciones de rutas, símbolos o esquemas SQL y los cambios fuera de alcance?
- **RQ3 (Seguridad y gobernanza):** ¿Reduce la incidencia de defectos de seguridad (consultas SQL no parametrizadas, validación ausente en backend, permisos omitidos) durante modificaciones asistidas por IA?
- **RQ4 (Transferibilidad entre modelos):** ¿Se mantiene la mejora al evaluar al menos dos categorías de modelos (modelo rápido/eficiente vs. modelo de razonamiento profundo)?

---

## 2. Condiciones Experimentales

| Condición | Descripción |
| :--- | :--- |
| **A — Baseline** | Agente sin `AGENTS.md`, sin skills bajo demanda, sin lista de archivos grandes ni checklist explícito de seguridad. Solo recibe el enunciado natural de la tarea. |
| **B — IA-Agent (Gobernado)** | Mismo modelo, mismo estado inicial del repositorio (`git checkout` idéntico) y mismo enunciado, pero con `AGENTS.md`, búsquedas acotadas, skills relevantes bajo demanda y checklist de seguridad. |

### Controles metodológicos
- Ejecutar cada tarea desde un commit limpio idéntico para evitar contaminación entre ejecuciones.
- Registrar el identificador exacto del modelo, nivel de razonamiento/esfuerzo, fecha y herramienta/IDE.
- Si es posible, realizar **al menos 2–3 repeticiones** por tarea/condición para reportar media/mediana y dispersión (no solo un mejor intento).

---

## 3. Banco de Tareas Sugerido (`N = 20` a `30` tareas)

Distribución balanceada para reflejar trabajo real de mantenimiento institucional:

| Categoría | Cantidad | Ejemplos representativos |
| :--- | :---: | :--- |
| **T1 — Componentes masivos (`>3K` LOC)** | 5 | Ajuste puntual de estado, filtro o validación sin romper lógica cercana. |
| **T2 — Replicación multi-archivo** | 4 | Propagar una regla o corrección a varios módulos similares sin omitir ninguno. |
| **T3 — Backend & APIs REST** | 5 | Validar entradas, ajustar controlador/servicio y preservar códigos de respuesta. |
| **T4 — SQL / Procedimientos almacenados** | 5 | Modificar o diagnosticar un SP parametrizado sin alterar contratos existentes. |
| **T5 — Seguridad, roles y permisos** | 5 | Auditar y corregir un control de acceso en servidor, manejo de archivos o sesiones. |
| **T6 — UI / Accesibilidad (WCAG)** | 3–6 | Mejorar contraste, navegación por teclado, roles ARIA y estados loading/error/empty. |

---

## 4. Métricas y Definiciones Operativas

| Métrica | Tipo | Definición exacta |
| :--- | :--- | :--- |
| `input_tokens` / `output_tokens` | Cuantitativa | Total reportado por la sesión/proveedor hasta el cierre de la tarea. |
| `turns` | Cuantitativa | Número de intercambios/pasos del agente hasta entregar la solución. |
| `wall_time_sec` | Cuantitativa | Tiempo total transcurrido (en segundos). |
| `task_pass` | Binaria (0/1) | `1` si cumple todos los criterios de aceptación y pasa las pruebas/verificación; `0` en caso contrario. |
| `hallucinated_refs` | Conteo | Rutas, tablas, columnas, endpoints o símbolos citados/usados que **no existen** en el repositorio. |
| `out_of_scope_files` | Conteo | Archivos modificados que no eran necesarios para resolver la tarea. |
| `security_violations` | Conteo | Incumplimientos del checklist mínimo de seguridad (SQL concatenado, falta de validación/autorización en servidor, exposición de secretos/stack traces). |

---

## 5. Formato de Registro (`results/runs.csv`)

Esquema recomendado (sin datos sensibles ni código privado):

```csv
task_id,category,model,reasoning_effort,condition,run,input_tokens,output_tokens,turns,wall_time_sec,task_pass,hallucinated_refs,out_of_scope_files,security_violations,notes
T1-01,massive_component,model-fast,medium,baseline,1,,,,,,,,,""
T1-01,massive_component,model-fast,medium,ia_agent,1,,,,,,,,,""
```

---

## 6. Análisis Estadístico Recomendado

- Reportar **mediana e IQR** (rango intercuartílico) además de media/desviación estándar, dado que tokens y tiempos suelen ser asimétricos.
- Para datos pareados (`Baseline` vs. `IA-Agent` sobre las mismas tareas):
  - **Variables continuas** (tokens, turnos, tiempo): prueba de **Wilcoxon signed-rank** y tamaño del efecto (*rank-biserial* o Cliff's delta).
  - **Variables binarias** (`task_pass`): prueba de **McNemar**.
- Publicar únicamente el `CSV` agregado/anonimizado y scripts de análisis (sin exponer repositorios privados).

---

## 7. Amenazas a la Validez (para documentar en el paper)

- **Validez interna:** variabilidad estocástica de los LLMs; mitigar con repeticiones y mismo commit inicial.
- **Validez externa:** resultados obtenidos en un ecosistema específico (`Angular + Node.js + SQL Server`); mitigar evaluando múltiples modelos y describiendo qué principios son agnósticos al stack.
- **Validez de constructo:** un revisor humano podría introducir sesgo al puntuar `task_pass` o `security_violations`; mitigar usando rúbrica binaria explícita, pruebas automatizadas y, si es posible, doble evaluación ciega.

---

## 8. Aprendizajes del Piloto (`v1.0`, `6/6` pares) y Endurecimiento `v2.0`

El piloto inicial sobre el sandbox sintético (`results/runs.csv`, 6 pares `baseline` vs. `ia_agent`) alcanzó `task_pass = 100%` en ambas condiciones (`p = 1`, efecto techo). Este hallazgo permite endurecer la fase confirmatoria (`v2.0`):

1. **Registro obligatorio de `input_tokens`, `output_tokens` y `wall_time_sec`:** incluso cuando ambas condiciones aciertan (`100%` vs. `100%`), la diferencia real de la Ingeniería de Contexto se manifiesta en **consumo de tokens, tiempo de pared y número de turnos**.
2. **Aislamiento estricto de `baseline`:** ejecutar la condición `baseline` en una **ventana/carpeta independiente** sin ningún `AGENTS.md` en directorios padre para evitar contaminación del workspace.
3. **Prompts basados en síntomas (sin rutas ni recetas):** formular tareas como reportes reales de usuario/auditoría para eliminar el efecto techo y evaluar búsqueda acotada, adherencia a contratos y disciplina de alcance.

