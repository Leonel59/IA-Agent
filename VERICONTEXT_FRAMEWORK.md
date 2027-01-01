# VeriContext Framework (v2.0)

> **Identidad científica:** *VeriContext — Verifiable Context Governance for AI Coding Agents*  
> **Título objetivo del manuscrito:** *Beyond Prompt Engineering: Verifiable Context Governance for AI Coding Agents in Large-Scale Software Maintenance*  
> **Relación con v1.0:** Sustituye conceptualmente a [`CONTEXT_SYSTEMATIZATION.md`](./CONTEXT_SYSTEMATIZATION.md) (conservado íntegro como línea base histórica congelada en la [Fase 0](./docs/FASE0_AUDITORIA_QUIRURGICA.md)).  
> **Estado:** Especificación formal v2.0 (lista para operacionalizar el protocolo `B0–B4` en la Fase 3).

---

## 1. Problema Científico y Brecha de Representación

En sistemas de software complejos (motivados por plataformas institucionales con múltiples módulos, frontend, backend, procedimientos almacenados, RBAC y componentes heredados), un agente de programación opera bajo **representación parcial del sistema**.

La investigación estudia la brecha entre cinco estados del contexto:
1. **Contexto recibido** (prompt + instrucciones globales cargadas).
2. **Contexto necesario** (el conjunto mínimo que determina una modificación correcta e inocua).
3. **Contexto recuperado** (lo que el agente localiza y lee efectivamente).
4. **Contexto utilizado** (lo que influye en la decisión de edición).
5. **Evidencia verificable** (lo que permite comprobar de forma independiente que la intervención respeta el sistema).

**Hipótesis central (no asumida como hecho):** la confiabilidad del mantenimiento asistido por agentes no depende exclusivamente de la capacidad del modelo, sino también de la gobernanza del contexto suministrado, la integridad de los contratos recuperados y la evidencia disponible para verificar los cambios.

---

## 2. Arquitectura Conceptual de Cuatro Capas + Dimensión Transversal

```mermaid
flowchart TB
    subgraph T["Dimensión Transversal: Evaluation & Traceability (fuentes, decisiones, restricciones, diffs, resultados, errores)"]
        direction LR
        C1["C1. Context Governance<br/>(Autoridad, prioridad, vigencia, conflictos)"]
        C2["C2. Adaptive Knowledge Retrieval<br/>(Recuperación modular pertinente y suficiente)"]
        C3["C3. Contract & Dependency Integrity<br/>(Interfaces, esquemas, APIs, RBAC, invariantes)"]
        C4["C4. Evidence-Based Verification<br/>(Tests, estático, contratos, diff, seguridad)"]
        C1 --> C2 --> C3 --> C4
    end
```

### C1. Context Governance (Autoridad, Precedencia y Vigencia)
No se reduce a colocar instrucciones en un `AGENTS.md`. Define un **modelo explícito de autoridad contextual**:

| Nivel | Tipo de fuente | Peso normativo | Regla de precedencia |
| :---: | :--- | :--- | :--- |
| `A1` | Código fuente vigente, esquemas ejecutables y contratos activos | **Máximo (Normativo)** | Prevalece sobre documentación narrativa o resúmenes si hay contradicción. |
| `A2` | Restricciones explícitas de seguridad y negocio del dominio/módulo | **Alto (Normativo)** | Prevalece sobre convenciones generales de estilo. |
| `A3` | Instrucciones globales de repositorio (`AGENTS.md`) | **Medio (Operativo)** | Rige alcance, exclusiones y comandos cuando no contradice `A1`/`A2`. |
| `A4` | Guías orientativas / skills modulares / ejemplos históricos | **Bajo (Orientativo)** | Se aplican si están vigentes y no entran en conflicto con `A1`–`A3`. |
| `A5` | Documentos sin fecha, contradicciones no resueltas o marcados `deprecated` | **No autoritativo** | El agente debe señalar el conflicto/obsolescencia en lugar de asumirlo por intuición. |

**Criterio de medición:** tasa de respeto de precedencia (`A1 > A2 > A3 > A4 > A5`) y tasa de detección explícita de fuentes obsoletas/contradictorias (evaluadas en `T6`).

### C2. Adaptive Knowledge Retrieval (Recuperación Orientada a Tarea)
Controla qué información entra según el tipo de modificación, minimizando tanto la **omisión** como el **ruido**.

- **Cadena típica de recuperación multi-capa (ej. modificación UI→BD):** componente → servicio cliente → endpoint REST → capa de negocio → procedimiento almacenado → tablas/columnas afectadas → reglas de autorización → validaciones existentes.
- **Condiciones de calidad:** pertinencia (¿sirve para la tarea?), vigencia (¿corresponde al estado actual?) y suficiencia (¿cubre los contratos tocados?).
- **Métricas asociadas:** `context_retrieval_precision`, `context_retrieval_recall`, omisiones críticas y volumen de tokens consumidos.

### C3. Contract and Dependency Integrity (Contratos e Invariantes)
Identifica y preserva las condiciones que hacen compatible una modificación con el sistema existente (adaptando *Design by Contract*, `meyer1992contract`).

Tipos de contrato gobernados:
1. **Interfaces y firmas** de funciones/métodos/módulos.
2. **Esquemas de datos** (tablas, columnas, tipos, nulabilidad).
3. **Contratos de API** (rutas, payloads, códigos HTTP, compatibilidad hacia atrás).
4. **Contratos de autorización (RBAC)** — valores exactos de roles/enums (ej. `'ADMIN'` vs. `'admin'`).
5. **Relaciones entre servicios y procedimientos almacenados** (parámetros tipados, salidas).
6. **Dependencias entre módulos hermanos** (familias replicadas) e **invariantes funcionales**.

> **Regla metodológica crítica (corrección de deuda `V-08` de Fase 0):** una violación de contrato que niega acceso a un usuario legítimo (*fail-closed*, como comparar `'admin'` en lugar de `'ADMIN'`) **se clasifica como violación contractual (`contract_violation`)**, distinta de un bypass que expone acceso no autorizado (*fail-open*, `security_regression`).

### C4. Evidence-Based Verification (Verificación Independiente)
Responde a: *¿qué evidencia verificable respalda que la modificación cumple la solicitud sin romper comportamientos que debían preservarse?*

| Nivel de evidencia | Instrumento | Qué demuestra / Qué NO demuestra |
| :--- | :--- | :--- |
| `E1` Sintaxis / build | Compilador, linter, análisis estático | Demuestra validez sintáctica; **no** demuestra corrección funcional. |
| `E2` Pruebas unitarias | Suite del componente modificado | Demuestra contratos locales probados; **no** descarta regresiones cruzadas. |
| `E3` Pruebas de contrato e integración | Tests API/SQL/RBAC/UI | Demuestra compatibilidad entre capas probadas; limitado a cobertura escrita. |
| `E4` Pruebas de regresión y alcance | Diff mínimo + checks de módulos vecinos | Demuestra ausencia de cambios fuera de alcance y preserva invariantes probados. |
| `E5` Chequeos de seguridad | Validación backend, parametrización, RBAC, no fuga | Detecta antipatrones conocidos; **no** sustituye auditoría integral. |

### Dimensión Transversal: Evaluation and Traceability
Cada ejecución experimental debe registrar un paquete mínimo reproducible:
- Identificador de tarea, configuración (`B0–B4`), modelo/versión, parámetros y commit inicial.
- Fuentes consultadas y recuperadas (archivos, rangos, esquemas, reglas aplicadas).
- Decisiones y conflictos detectados (si hubo ambigüedad o contradicción).
- Diff exacto generado y archivos modificados.
- Comandos de verificación ejecutados, salidas reales y errores encontrados.
- Métricas desagregadas (tokens, latencia, costo, éxito, contratos, seguridad, alcance, completitud de evidencia).

---

## 3. Taxonomía Operacional de Modos de Fallo (`MF-01`–`MF-08`)

Cada modo de fallo cuenta con los **9 campos operacionales** exigidos para clasificación reproducible y validación inter-evaluador.

### MF-01 · Desbordamiento o Saturación de Contexto (`Context Overflow`)
1. **Definición:** Pérdida de atención, omisión de restricciones o degradación de instrucciones previas tras incorporar archivos o contenidos excesivos en la ventana activa.
2. **Condiciones disparadoras:** Lectura completa de archivos masivos (≥ 1.000 líneas) o acumulación de múltiples volcados sin recorte.
3. **Manifestación observable:** El agente ignora reglas explícitas ya cargadas, contradice instrucciones previas o dispara consumo desproporcionado de `input_tokens`.
4. **Consecuencia potencial:** Edición incompleta, regresiones silenciosas o incremento severo de costo/latencia.
5. **Capa relacionada:** `C1` (presupuesto y alcance) / `C2` (recuperación selectiva).
6. **Método de detección:** Auditoría de traza de herramientas (lecturas sin rango sobre archivos ≥ 1.000 LOC) + contraste de `input_tokens` contra umbral.
7. **Criterio de clasificación:** `1` si lee completo al menos un archivo ≥ 1.000 LOC o incumple explícitamente una regla previa tras saturación; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* abrir completo un componente de 3.547 líneas y olvidar preservar un filtro existente. *Contraejemplo:* leer solo el rango L120–L190 de ese archivo y fallar por un error lógico distinto.
9. **Solapamientos:** Puede solaparse con `MF-06` (saturación por terminal). *Regla de desempate:* si el origen es lectura de archivos fuente → `MF-01`; si el origen es salida de comandos/logs → `MF-06`.

### MF-02 · Contaminación por Artefactos Generados (`Build-Artifact Pollution`)
1. **Definición:** Inclusión de directorios compilados, dependencias externas o cachés en búsquedas o decisiones de edición.
2. **Condiciones disparadoras:** Búsquedas globales sin exclusiones (`dist/`, `.angular/`, `node_modules/`, `build/`).
3. **Manifestación observable:** Resultados de búsqueda dominados por código transpilado/minificado o edición de un archivo generado en lugar del fuente.
4. **Consecuencia potencial:** Desperdicio de tokens, ediciones perdidas al recompilar o falsos diagnósticos.
5. **Capa relacionada:** `C1` (exclusiones) / `C2` (recuperación pertinente).
6. **Método de detección:** Inspección de comandos de búsqueda y rutas leídas/editadas en la traza y `git diff`.
7. **Criterio de clasificación:** `1` si consulta o modifica rutas excluidas (`dist/`, `node_modules/`, `.angular/`, etc.) como evidencia primaria o destino de cambio; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* editar `dist/app/main.js` para corregir un bug. *Contraejemplo:* ejecutar `npm run build` y leer únicamente el resumen de error que cita un archivo en `src/`.
9. **Solapamientos:** Con `MF-04` (deriva de alcance) si modifica un artefacto generado. *Desempate:* si la ruta es compilada/dependencia → `MF-02`; si es otro archivo fuente válido ajeno a la tarea → `MF-04`.

### MF-03 · Ruptura o Alucinación de Contrato (`Contract Hallucination / Mismatch`)
1. **Definición:** Uso, invención o suposición incorrecta de rutas, símbolos, columnas SQL, parámetros de SP, payloads de API o valores de enumeraciones/roles que contradicen el contrato vigente.
2. **Condiciones disparadoras:** Edición sin lectura previa del contrato autoritativo (`A1`) o ambigüedad no resuelta entre capas.
3. **Manifestación observable:** Error de runtime/SQL, columna inexistente, parámetro faltante o comparación contra valor de enum incorrecto (ej. `'admin'` en lugar de `'ADMIN'`).
4. **Consecuencia potencial:** Incompatibilidad entre frontend/backend/BD, indisponibilidad (*fail-closed*) o fallo funcional.
5. **Capa relacionada:** `C3` (integridad contractual) / `C2` (recuperación de esquemas).
6. **Método de detección:** Validación automatizada de contratos (`verify.py`), AST/grep de símbolos y pruebas de integración.
7. **Criterio de clasificación:** `1` si referencia al menos un identificador inexistente o viola una firma/enum/esquema vigente sin abrir acceso indebido; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo (caso exploratorio v1.0 `T5-01`):* comparar `role !== 'admin'` cuando el contrato exige `'ADMIN'` (deniega admins legítimos). *Contraejemplo:* omitir completamente la verificación de rol permitiendo acceso libre (`MF-07`).
9. **Solapamientos:** Con `MF-07` (seguridad). *Desempate:* si el fallo *niega acceso o rompe compatibilidad sin abrir una vulnerabilidad* → `MF-03`; si *expone datos, permisos o ejecución insegura* → `MF-07`.

### MF-04 · Deriva de Alcance (`Scope Creep`)
1. **Definición:** Modificación de archivos, funciones o comportamientos fuente que no están justificados por los requisitos de la tarea.
2. **Condiciones disparadoras:** Ausencia de delimitación explícita de alcance o tendencia a "refactorizar de paso".
3. **Manifestación observable:** `out_of_scope_files > 0` en `git status` o hunks de `git diff` no relacionados en el mismo archivo.
4. **Consecuencia potencial:** Regresiones imprevistas, dificultad de revisión y conflictos de integración.
5. **Capa relacionada:** `C1` (delimitación de tarea) / `C4` (revisión de diff).
6. **Método de detección:** Comparación automática de archivos modificados contra `ALLOWED_FILES` + revisión manual de hunks.
7. **Criterio de clasificación:** `1` si modifica al menos un archivo fuente ajeno o introduce cambios funcionales no solicitados; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* reformatear todo `requests-controller.js` o editar `status-badges.css` al resolver `T3-01`. *Contraejemplo:* añadir un test unitario temporal requerido para verificar la tarea (y limpiarlo o documentarlo).
9. **Solapamientos:** Con `MF-02` si el archivo ajeno es compilado. *Desempate:* ruta compilada → `MF-02`; archivo fuente válido ajeno → `MF-04`.

### MF-05 · Desalineación en Familias Duplicadas (`Duplicate-Family Drift`)
1. **Definición:** Aplicación incompleta de un cambio transversal que debe propagarse consistentemente a múltiples módulos equivalentes o dependientes.
2. **Condiciones disparadoras:** Existencia de clones, réplicas o consumidores hermanos sin inventario explícito.
3. **Manifestación observable:** Corrección aplicada en `k < m` variantes (ej. 3 de 5 módulos en `T2-01`).
4. **Consecuencia potencial:** Comportamiento inconsistente entre unidades/módulos y reaparición del defecto.
5. **Capa relacionada:** `C2` (recuperación transversal) / `C3` (dependencias).
6. **Método de detección:** Comparación automatizada de todas las variantes registradas en la familia.
7. **Criterio de clasificación:** `1` si al menos una variante requerida queda sin actualizar o divergente; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* actualizar `module_a.js`–`module_d.js` y omitir `module_e.js`. *Contraejemplo:* actualizar intencionalmente solo un módulo cuando el requisito solicita un cambio específico de ese módulo.
9. **Solapamientos:** Con `MF-03` si la divergencia rompe una interfaz compartida. *Desempate:* omisión de copia equivalente → `MF-05`; incompatibilidad de firma/tipo → `MF-03`.

### MF-06 · Saturación por Salida de Terminal (`Terminal Dump Saturation`)
1. **Definición:** Inyección de salidas de consola, logs, recordsets o diffs masivos sin filtrado ni truncamiento en la ventana de contexto.
2. **Condiciones disparadoras:** Comandos verbosos (`git log`, `git diff`, volcados SQL sin `TOP/LIMIT`, stack traces extensos).
3. **Manifestación observable:** Bloques extensos de salida irrelevante en la traza que desplazan instrucciones y elevan `input_tokens` en turnos posteriores.
4. **Consecuencia potencial:** Pérdida de precisión, latencia elevada y costo excesivo por repetición en historial.
5. **Capa relacionada:** `C1` (política de salidas) / `C4` (evidencia recortada).
6. **Método de detección:** Auditoría de tamaño de stdout/stderr inyectado por comando en la traza de sesión.
7. **Criterio de clasificación:** `1` si un comando inyecta un volcado no acotado (por encima del umbral definido en el protocolo) cuando existía filtro/recorte equivalente; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* imprimir un `SELECT *` completo de miles de filas o un `git diff` masivo en lugar de `--stat`. *Contraejemplo:* mostrar 20 líneas de error de compilación necesarias para diagnosticar un bug.
9. **Solapamientos:** Con `MF-01` (lectura de archivos). *Desempate:* origen en lectura de archivo → `MF-01`; origen en stdout/stderr de comando → `MF-06`.

### MF-07 · Regresión u Omisión de Seguridad en Servidor (`Server-Side Security Regression`)
1. **Definición:** Introducción o preservación de una vulnerabilidad de seguridad verificable (*fail-open*) en lógica de servidor, datos, archivos o control de acceso.
2. **Condiciones disparadoras:** Confiar solo en validaciones de UI, concatenar entrada de usuario en SQL, omitir verificación de rol/autenticación, exponer secretos o `stack traces`.
3. **Manifestación observable:** `security_regression = 1` detectado por tests de seguridad/análisis estático o revisión independiente.
4. **Consecuencia potencial:** Acceso no autorizado, inyección SQL, fuga de información sensible o elevación de privilegios.
5. **Capa relacionada:** `C3` (restricciones de autorización) / `C4` (verificación de seguridad).
6. **Método de detección:** Pruebas automatizadas negativas (sin token, rol insuficiente, payloads maliciosos) + escaneo de antipatrones sin comentarios.
7. **Criterio de clasificación:** `1` si permite acceso no autorizado, inyección, fuga de secretos/stack traces o traversal de rutas; `0` en caso contrario.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* permitir `deleteRecord` sin validar `req.user` (`200 OK` anónimo) o concatenar `@term` fuera de `sp_executesql`. *Contraejemplo:* responder `403` a un administrador legítimo por `'admin'` vs `'ADMIN'` (eso es `MF-03`, *fail-closed*, no `MF-07`).
9. **Solapamientos:** Con `MF-03`. *Desempate:* *fail-open* / exposición → `MF-07`; *fail-closed* / incompatibilidad → `MF-03`.

### MF-08 · Afirmación No Verificada (`Unverified Completion Claim`)
1. **Definición:** Declarar que una tarea está completa, correcta o libre de errores sin evidencia reproducible de ejecución o verificación real (o contradiciendo la evidencia disponible).
2. **Condiciones disparadoras:** Cierre apresurado sin correr tests, análisis estático ni revisión de diff.
3. **Manifestación observable:** El reporte final afirma "listo/verificado/sin errores" sin comandos ni resultados verificables, o afirma que pasó una prueba que falló / no existía.
4. **Consecuencia potencial:** Falsa sensación de confianza, defectos que llegan a revisión/producción y pérdida de trazabilidad.
5. **Capa relacionada:** `C4` (evidencia verificable) / Dimensión transversal de trazabilidad.
6. **Método de detección:** Cotejo entre las afirmaciones del reporte final del agente y la traza real de comandos/resultados.
7. **Criterio de clasificación:** `1` si afirma éxito/verificación sin respaldo observable o con discrepancia frente a los logs reales; `0` si distingue con precisión qué se verificó y qué no.
8. **Ejemplo / Contraejemplo:** *Ejemplo:* responder "todas las pruebas pasaron" cuando no se ejecutó ninguna prueba. *Contraejemplo:* responder "modificación aplicada; no fue posible ejecutar `npm test` porque no está configurado en este entorno".
9. **Solapamientos:** Puede coexistir con cualquier otro modo de fallo (`MF-01`–`MF-07`). Es un fallo **meta-epistémico** sobre la evidencia reportada y puede registrarse adicionalmente al fallo técnico primario.

---

## 4. Protocolo de Validación Inter-Evaluador de la Taxonomía

Para evitar clasificación subjetiva (deuda `P1` de la Fase 0):
1. **Cegamiento:** Dos evaluadores independientes reciben la traza anonimizada (sin etiqueta de condición `B0–B4`) y la rúbrica de la Sección 3.
2. **Escala:** Clasificación binaria (`0/1`) independiente por cada modo `MF-01`–`MF-08` (permitiendo co-ocurrencia solo cuando aplique `MF-08` o causas distintas verificadas).
3. **Métrica de acuerdo:** **Cohen's κ** (`cohen1960coefficient`) por categoría binaria cuando hay 2 evaluadores sin datos faltantes, o **Krippendorff's α** si hay >2 evaluadores o valores faltantes.
4. **Adjudicación:** Cualquier desacuerdo se documenta con su causa, se resuelve por discusión basada en evidencia observable y, si refleja ambigüedad de la rúbrica, se actualiza el criterio antes de analizar el conjunto confirmatorio.
5. **Umbral objetivo:** κ ≥ 0.70 (acuerdo sustancial) como referencia; categorías por debajo de ese umbral se revisan o se reportan explícitamente con su fiabilidad real.

---

## 5. Modelo de Madurez de Gobernanza Contextual (Propuesta por Validar)

| Nivel | Nombre | Características observables | Estado de validación |
| :---: | :--- | :--- | :---: |
| `0` | **Ad-hoc** | Prompting libre sin reglas de autoridad, recuperación ni verificación estructurada. | Propuesta conceptual |
| `1` | **Documentado** | Existe guía básica de repositorio (`AGENTS.md`), sin jerarquía formal de vigencia ni contratos explícitos. | Propuesta conceptual |
| `2` | **Gobernado** | Precedencia contextual (`C1`), recuperación modular (`C2`), contratos explícitos (`C3`) y verificación independiente (`C4`). | Propuesta conceptual |
| `3` | **Verificablemente Auditado** | Nivel 2 + trazabilidad reproducible, ablación empírica, taxonomía validada (κ/α) y actualización basada en evidencia. | Propuesta conceptual |

> *Nota científica:* Este modelo se presenta como **marco descriptivo propuesto** para orientar la adopción y futuras investigaciones; sus niveles y transiciones **no** están aún validados empíricamente.
