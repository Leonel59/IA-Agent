# AGENTS.md (Plantilla Base — Ingeniería de Contexto)

> Plantilla genérica y anonimizada derivada de la metodología **IA-Agent**. Copia este archivo a la raíz de tu repositorio como `AGENTS.md` y adapta las secciones marcadas con `[...]`.

## 1. Objetivo del Sistema

`[Nombre del sistema]`: breve descripción de negocio, stack principal y prioridad técnica (estabilidad, seguridad, mantenibilidad).

## 2. Estructura del Repositorio

- `[frontend/]`: `[framework, versión, librerías principales]`
- `[backend/]`: `[runtime, framework, motor de base de datos]`
- `[database/ o *.sql]`: `[migraciones, procedimientos almacenados, vistas]`
- **Carpetas excluidas (no leer ni editar):** `node_modules/`, `dist/`, `build/`, `.cache/`, `uploads/` o artefactos generados.

## 3. Reglas Generales

- No revertir cambios existentes sin confirmación explícita.
- No modificar archivos no relacionados con la tarea.
- Seguir los patrones locales del área antes de introducir abstracciones nuevas.
- Preferir cambios pequeños, claros y verificables.
- No agregar dependencias nuevas salvo justificación explícita.
- Nunca hardcodear secretos, tokens, credenciales ni URLs privadas.
- Mantener compatibilidad con `[OS / Shell del equipo, ej. Windows PowerShell / Linux bash]`.

## 4. Presupuesto de Contexto (Eficiencia)

### Umbral de lectura parcial
- **A partir de `1.000` líneas, no leer el archivo completo.**
- Primero localizar el símbolo con `git grep`, `rg` o `Select-String`, y luego leer únicamente el rango de líneas relevante.

### Archivos grandes conocidos (completar)
| Líneas aprox. | Ruta | Notas |
| ---: | :--- | :--- |
| `[N]` | `[ruta/archivo-grande]` | `[responsabilidad principal]` |

### Archivos duplicados o casi idénticos (si aplica)
- `[ruta/variante-a]`, `[ruta/variante-b]`: para comprender lógica basta leer uno; para aplicar un cambio funcional, replicar y verificar en todos.

### Búsquedas acotadas
- Buscar siempre sobre código fuente, nunca sobre salidas de build.
- Limitar la salida de terminal (ej. `git log --oneline -20`, `git diff --stat`, filtros de `ERROR|WARNING`).
- Redirigir salidas extensas de scripts a un archivo temporal `_tmp_out.*` y eliminarlo al finalizar.

## 5. Flujo Recomendado de Trabajo

1. Identificar qué capas afecta la tarea (`frontend`, `backend`, `SQL`, `infra`).
2. Localizar archivos y símbolos con búsquedas acotadas.
3. Leer configuración y patrones cercanos.
4. Implementar el cambio mínimo correcto siguiendo el estilo local.
5. Ejecutar únicamente las verificaciones pertinentes al área tocada.
6. Reportar: archivos modificados, pruebas ejecutadas, resultados y riesgos pendientes.

## 6. Checklist Mínimo de Seguridad

Activar revisión de seguridad cuando la tarea toque autenticación, JWT/sesiones, roles/permisos, carga/descarga de archivos, correo/notificaciones, SQL, filtros, reportes o variables de entorno:

- [ ] Entradas validadas en backend (no confiar solo en frontend).
- [ ] Consultas SQL estrictamente parametrizadas.
- [ ] Permisos verificados en servidor (no depender solo de ocultamiento en UI/guards).
- [ ] Secretos y credenciales fuera del código fuente.
- [ ] Respuestas HTTP sin stack traces ni datos internos sensibles.
- [ ] Manejo seguro de rutas, nombres y tipos de archivo.

## 7. Formato de Respuesta Esperado del Agente

- Directo, verificable y sin relleno.
- Listar archivos tocados y comandos ejecutados.
- Indicar explícitamente si algo no pudo verificarse.
