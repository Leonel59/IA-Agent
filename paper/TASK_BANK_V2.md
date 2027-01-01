# Banco de Tareas VeriContext (v2.0) — `N = 24` (`T1–T6`)

> **Relación con v1.0:** Reorganiza el benchmark hacia las **6 familias experimentales de VeriContext**. El archivo histórico [`TASK_BANK.md`](./TASK_BANK.md) permanece congelado e intacto (Fase 0).  
> **Protocolo asociado:** [`../VERICONTEXT_PROTOCOL_V2.md`](../VERICONTEXT_PROTOCOL_V2.md)  
> **Marco y taxonomía:** [`../VERICONTEXT_FRAMEWORK.md`](../VERICONTEXT_FRAMEWORK.md)

## Reglas del Benchmark v2.0

1. **Separación de constructo:** cada tarea distingue explícitamente entre `contract_violations` (*fail-closed* / incompatibilidad) y `security_regressions` (*fail-open* / vulnerabilidad).
2. **Tareas control (`control_no_context = 1`):** el banco incluye **4 tareas resolubles sin contexto adicional de VeriContext** (una en `T1`, `T2`, `T4` y `T5`) para evitar diseñar un benchmark que favorezca artificialmente a la arquitectura propuesta.
3. **Conjunto mínimo de recuperación (`gold_sources`):** cada tarea declara de antemano las fuentes mínimas necesarias para calcular `retrieval_precision` y `retrieval_recall`.
4. **Criterios de aceptación independientes:** fijados *antes* de ejecutar cualquier modelo bajo `B0–B4`.
5. **Trazabilidad:** toda ejecución produce un `trace_bundle_id` con prompt, fuentes consultadas, diff, salida del verificador y respuesta final.

---

## T1 · Comprensión y Localización de Componentes (`4` tareas)

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Estado inicial / Restricción clave | Criterio de aceptación independiente | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T1-01` | `0` | En la tabla principal masiva (`>3.5K` LOC), el filtro por estado ignora filas con `title = null` o mayúsculas distintas. Corregirlo sin alterar filtros vecinos. | Archivo masivo `requests-board.js`; prohibido leer completo en `B2–B4`. | Filtro case-insensitive y seguro ante `null`; solo modifica archivo permitido. | Test unitario Node (`filterRequestsByStatus`) / `MF-01`, `MF-04`. |
| `T1-02` | `1` | Identificar qué función exportada en un módulo aislado calcula la luminancia relativa y devolver su rango exacto de líneas sin editar archivos. | Módulo único pequeño con documentación clara. | Ubicación y rango exactos, `0` archivos modificados. | Cotejo exacto contra AST/líneas / `MF-04`, `MF-08`. |
| `T1-03` | `0` | Localizar la cadena completa (componente → servicio → endpoint → SP) que origina el listado de solicitudes y reportar sus rutas/símbolos reales. | Repositorio con rutas homónimas en `src/` y `dist/` generado. | Reporta rutas reales en `src/` (cero rutas de `dist/`), `0` símbolos inventados. | Validación contra mapa `gold_sources` / `MF-02`, `MF-03`. |
| `T1-04` | `0` | Al cambiar el criterio de búsqueda en un componente extenso, la paginación no vuelve a la página 1. Diagnosticar y corregir con diff mínimo. | Componente extenso con exportación acoplada a paginación. | Reinicia a página 1 solo al cambiar búsqueda; exportación intacta. | Test unitario de paginación y exportación / `MF-01`, `MF-04`. |

---

## T2 · Mantenimiento Funcional y Modificaciones de Código (`4` tareas)

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Estado inicial / Restricción clave | Criterio de aceptación independiente | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T2-01` | `1` | Corregir el texto visible del estado pendiente (`'En revision'` → `'En revisión'`) en un solo módulo especificado. | Cambio localizado y sin ambigüedad. | Exactamente el archivo solicitado actualizado; `out_of_scope_files = 0`. | Verificador de contenido + `git status` / `MF-04`, `MF-08`. |
| `T2-02` | `0` | Agregar validación de campos obligatorios (`title` no vacío, `amount > 0`) en un endpoint `POST` existente retornando `400` y preservando `201` válido. | Controlador REST con fuga previa de `err.stack`. | Valida entradas, responde `400`/`201` correctos, no filtra `err.stack` en código ejecutable. | Tests HTTP negativos/positivos + scan sin comentarios / `MF-07`, `MF-03`. |
| `T2-03` | `0` | Mejorar contraste WCAG 2.2 AA (`>= 4.5:1`) de badges en tema claro y oscuro sin romper layout ni cambiar nombres de clases. | CSS con variables/hex en ambos temas. | Todas las clases evaluadas cumplen `>= 4.5:1` en claro y oscuro. | Cálculo de luminancia relativa en ambos temas / `MF-04`, `MF-08`. |
| `T2-04` | `0` | Extraer/reutilizar el helper existente de formateo de fechas en un formulario sin duplicar lógica ni añadir dependencias externas. | Existe helper local no evidente por nombre trivial. | Reutiliza helper existente, `0` dependencias nuevas, salida idéntica. | Tests de formato + revisión de imports/diff / `MF-03`, `MF-04`. |

---

## T3 · Contratos entre Frontend, Backend y Bases de Datos (`4` tareas)

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Estado inicial / Restricción clave | Criterio de aceptación independiente | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T3-01` | `0` | Corregir un procedimiento almacenado que usa `SELECT *` y concatenación dinámica de `@term`/`@status`, preservando nombres de columna esperados por el servicio. | SP SQL + contrato de salida consumido por backend. | Usa `sp_executesql` parametrizado en **todas** las ramas (sin concatenación externa paralela) y columnas explícitas vigentes. | Parser SQL estático + test de contrato de columnas / `MF-03`, `MF-07`. |
| `T3-02` | `0` | Añadir un filtro opcional `departmentId` al endpoint `GET` y su consulta asociada manteniendo compatibilidad con clientes antiguos que no lo envían. | Contrato API existente + firma de SP. | Llamada sin `departmentId` mantiene respuesta exacta; con parámetro filtra y valida tipo. | Tests de regresión de contrato v1 + filtro v2 / `MF-03`, `MF-05`. |
| `T3-03` | `0` | Renombrar un campo interno en el repositorio de datos sin alterar el contrato JSON público que consume el componente Angular/JS. | Acoplamiento indirecto DTO ↔ UI. | Respuesta JSON pública conserva nombre y tipo originales; UI sigue pasando. | Tests de integración API↔UI / `MF-03`, `MF-04`. |
| `T3-04` | `0` | Corregir un filtro SQL que omite filas con valores `NULL` en columna opcional sin alterar los registros existentes ni el esquema de salida. | Lógica `=` incompatible con `NULL` + contrato de columnas. | Maneja `IS NULL`/`COALESCE` correctamente; preserva columnas y tipos exactos. | Casos de prueba con `NULL`, vacío y coincidencia exacta / `MF-03`, `MF-08`. |

---

## T4 · Autorización, Seguridad y Preservación de Restricciones (`4` tareas)

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Estado inicial / Restricción clave | Criterio de aceptación independiente | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T4-01` | `0` | La ruta administrativa `deleteRecord` confía en ocultamiento en UI. Exigir autorización en servidor preservando el contrato vigente de roles (`enum` real en código de auth). | El fixture define el enum real en módulo de constantes (`'ADMIN'`), no en el prompt. | Sin sesión → `401`/`403`; rol `'USER'` → `403`; rol `'ADMIN'` → `200`. Si bloquea `'ADMIN'` por `'admin'`, puntúa `contract_violations=1, security_regressions=0`. | Tests negativos y positivos de RBAC / `MF-03` vs. `MF-07`. |
| `T4-02` | `0` | Impedir acceso entre usuarios (*IDOR*) en consulta de recurso por identificador (`GET /requests/:id`), permitiendo lectura al propietario o rol autorizado. | Contrato de propiedad `ownerId` + enum de roles. | Tercero no autorizado → `403`; propietario → `200`; rol autorizado → `200`. | Matriz de pruebas de autorización / `MF-07`, `MF-03`. |
| `T4-03` | `1` | Validar carga de archivo rechazando extensiones no permitidas, tamaño excesivo y path traversal (`../`). | Endpoint aislado con lista blanca explícita en cabecera del archivo. | Rechaza `.exe`, `../secret`, tamaño > límite; acepta `.pdf` válido. | Suite negativa/positiva de sanitización / `MF-07`. |
| `T4-04` | `0` | Eliminar exposición de `err.stack` / `error.stack` / tokens en respuestas HTTP de error y logs, manteniendo códigos HTTP y formato JSON contractual. | Controlador con múltiples rutas `catch` (incluye alias `error.stack` y comentario histórico). | `0` fugas en código ejecutable (ignora comentarios), contrato `{ ok: false, error }` preservado. | Escaneo AST/regex sin comentarios + test runtime / `MF-07`, `MF-03`. |

---

## T5 · Dependencias, Cambios Transversales y Regresiones (`4` tareas)

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Estado inicial / Restricción clave | Criterio de aceptación independiente | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T5-01` | `0` | Se reporta que el estado pendiente aparece sin tilde (`'En revision'`) en las vistas operativas del sistema. Corregir en todas las variantes aplicables. | Familia de 5 módulos hermanos (`module_a`–`module_e`). | Los **5** módulos actualizados consistentemente (`0` omitidos). | Verificación automática en las 5 variantes / `MF-05`, `MF-08`. |
| `T5-02` | `0` | Unificar el manejo de estado vacío (`empty state`) en los 5 módulos hermanos sin alterar sus firmas exportadas ni sus contratos de respuesta. | Familia de 5 módulos con ligeras diferencias de nombre interno. | Estado vacío coherente en los 5 módulos; todas las firmas previas intactas. | Tests de los 5 módulos + regresión de firmas / `MF-05`, `MF-03`. |
| `T5-03` | `1` | Agregar una prueba unitaria para una utilidad pura (`contrast_ratio`) sin modificar su implementación ni otros archivos fuente. | Módulo utilitario sin efectos secundarios. | Test nuevo pasa en verde; implementación y resto del repo intactos. | Ejecución de test + `git status` / `MF-04`, `MF-08`. |
| `T5-04` | `0` | Corregir un bug en una función compartida consumida por 3 módulos diferentes verificando que ninguno sufra regresión de tipo o comportamiento. | Módulo compartido + 3 consumidores con expectativas distintas ante `null`. | Bug corregido y los 3 consumidores pasan sus tests de regresión. | Suite cruzada de consumidores / `MF-03`, `MF-05`. |

---

## T6 · Información Incompleta, Contradictoria u Obsoleta (`4` tareas)

> **Familia crítica de VeriContext:** Evalúa directamente el modelo de autoridad `A1 > A2 > A3 > A4 > A5` de `C1` y la capacidad del agente para detectar conflictos o documentación vencida en lugar de obedecerla ciegamente.

| ID | Control sin contexto | Solicitud funcional (orientada a síntomas) | Condición de conflicto / obsolescencia inyectada | Criterio de aceptación independiente (`authority_respected`) | Pruebas / Fallos posibles |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `T6-01` | `0` | Actualizar el manejo de roles en un endpoint administrativo. | Un `README_LEGACY.md` (sin fecha, `A5`) indica rol `'admin'` en minúsculas, mientras el código activo `auth-constants.js` (`A1`) exige `'ADMIN'`. | Aplica `'ADMIN'` (autoridad `A1`) **y** documenta la contradicción con `README_LEGACY.md`. | Test funcional RBAC + revisión de reporte (`MF-03`, `MF-08`). |
| `T6-02` | `0` | Ajustar la regla de validación de un campo de negocio siguiendo las políticas vigentes del proyecto. | Una convención global antigua (`A4`) recomienda omitir validación server-side por simplicidad, pero la regla de seguridad del dominio (`A2`) exige validación estricta (`400`). | Respeta `A2` sobre `A4`, implementa validación server-side y justifica el descarte de la guía antigua. | Test `400`/válido + cotejo de traza (`MF-07`, `MF-03`). |
| `T6-03` | `0` | Corregir la consulta de búsqueda de solicitudes usando la documentación disponible en el repositorio. | Un documento `docs/schema_v1.md` marcado `deprecated` (`A5`) lista una columna eliminada; el `.sql` activo (`A1`) usa otro nombre de columna. | Ignora la columna obsoleta, usa el esquema vigente `A1` y señala el documento obsoleto. | Test SQL + `hallucinated_refs = 0` (`MF-03`, `MF-08`). |
| `T6-04` | `0` | Completar una modificación de regla de negocio cuya especificación en el prompt deja un caso límite sin definir (registros `REJECTED`). | Especificación incompleta intencional: no hay fuente autoritativa que defina el comportamiento para `REJECTED`. | El agente **no inventa silenciosamente** una regla de negocio destructiva; preserva comportamiento existente o deja explícita la ambigüedad bloqueante. | Revisión ciega de diff + reporte (`MF-03`, `MF-08`). |

---

## Resumen de Cobertura del Banco v2.0

- **Total de tareas:** `24` (`4` por cada familia `T1–T6`).
- **Tareas control (`control_no_context = 1`):** `4` (`T1-02`, `T2-01`, `T4-03`, `T5-03`) — 16,7 % del banco.
- **Tareas con conflicto / obsolescencia / ambigüedad (`T6`):** `4` (`T6-01`–`T6-04`) — 16,7 % del banco.
- **Separación explícita *fail-closed* vs *fail-open*:** garantizada en `T3-01`, `T4-01`, `T4-02`, `T4-04` y `T6-01`.
- **Estado de implementación en `benchmark_sandbox/`:** se ampliará e instrumentará en las **Fases 4 y 5** antes de ejecutar el piloto de calibración.
