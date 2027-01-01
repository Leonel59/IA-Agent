# Fase 5 · Piloto de Calibración, Aislamiento y Análisis de Potencia

> **Estado:** Infraestructura y diagnóstico de potencia completados (`22/22` tests `PASS`). **Pendiente de ejecución real de LLM** con telemetría de proveedor para fijar el `N` confirmatorio y etiquetar `v2.0-frozen`.  
> **Fecha:** 2026-12-31  
> **Regla de honestidad científica:** En esta fase **no** se fabrican ni simulan ejecuciones de modelos. Solo se reportan cálculos exactos sobre el piloto real v1.0 congelado y pruebas reales sobre la infraestructura.

---

## 1. Diagnóstico Cuantitativo del Piloto Real v1.0 (`runs.csv`)

Ejecutado con `py -B paper/power_analysis_v2.py --baseline-pass 12 --total-pairs 12`:

- **Tasa base (`task_pass`):** `12/12 = 1.000` (umbral de efecto techo: `0.95`).
- **`ceiling_effect_detected`:** **`true`**.
- **Recomendación:** incrementar complejidad/ambigüedad (familias `T3`, `T4`, `T6`) y complementar éxito binario con métricas continuas (`input_tokens`, `output_tokens`, `wall_time_sec`, `contract_violations`, `cost_usd`).

---

## 2. Rejilla de Potencia Estadística (`power = 0.80`, bilateral)

Calculada para `5` contrastes de ablación (`B0 vs B1`, `B1 vs B2`, `B2 vs B3`, `B3 vs B4`, `B0 vs B4`), tanto sin ajuste (`α = 0.05`) como con ajuste conservador tipo Holm/Bonferroni (`α_adj = 0.01`):

| Tipo de prueba | Tamaño de efecto / supuesto | `N` pares (`α = 0.05`) | `N` pares (`α_holm = 0.01`) | Lectura práctica |
| :--- | :--- | ---: | ---: | :--- |
| Continua pareada (`dz`) | `dz = 0.80` (grande) | `15` | `21` | `N = 12` de v1.0 era insuficiente incluso para un efecto grande. |
| Continua pareada (`dz`) | `dz = 0.50` (medio) | `34` | `49` | Objetivo realista para diferencias de tokens/latencia/costo. |
| Continua pareada (`dz`) | `dz = 0.30` (pequeño) | `90` | `132` | Solo viable si el piloto real justifica este MDE. |
| McNemar binario | `p_disc = 0.30, OR = 5.0` | `57` | `85` | Exige tareas realmente discriminativas (sin efecto techo). |
| McNemar binario | `p_disc = 0.30, OR = 3.0` | `103` | `153` | Tamaño típico para mejora moderada en tasa de éxito. |
| McNemar binario | `p_disc = 0.20, OR = 3.0` | `155` | `231` | Exige una muestra amplia y presupuesto multi-modelo. |

> **Conclusión:** No existe justificación estadística para fijar `1.800` ejecuciones arbitrarias *ni* para repetir `N = 12`. Con el piloto de calibración real (`60` celdas: `6` tareas × `5` condiciones `B0–B4` × `2` repeticiones por modelo), se observarán `dz`, `p_disc` y varianza reales para fijar `N` definitivo de la Fase 6.

---

## 3. Auditoría Forense de Aislamiento (`calibration_runner.py`)

Prueba real ejecutada sobre `benchmark_sandbox/src/security`:
```bash
py -B benchmark_sandbox/calibration_runner.py --check-isolation benchmark_sandbox/src/security
```
Resultado real (exit code `1`, fuga detectada correctamente):
```json
{
  "isolated": false,
  "leaks": [
    "C:\\Users\\Leo\\Documents\\IA-Agent\\benchmark_sandbox\\AGENTS.md"
  ]
}
```
Esto demuestra empíricamente por qué **ninguna corrida `B0` (Baseline)** puede ejecutarse dentro del árbol `benchmark_sandbox/` mientras exista `AGENTS.md` en una carpeta ancestro. Toda ejecución `B0` debe lanzarse en un directorio temporal externo validado con `--check-isolation` en verde (`"isolated": true`).

---

## 4. Artefactos de Calibración Generados

- [`paper/power_analysis_v2.py`](../paper/power_analysis_v2.py) — Calculadora determinista de potencia y efecto techo (stdlib puro).
- [`benchmark_sandbox/calibration_runner.py`](../benchmark_sandbox/calibration_runner.py) — Validador de aislamiento, generador de agenda contrabalanceada y scaffolder de `trace_bundle_id`.
- [`results/calibration_schedule_v2.csv`](../results/calibration_schedule_v2.csv) — Agenda determinista de **`60` celdas** (`T1-01`, `T2-02`, `T3-01`, `T4-01`, `T5-01`, `T6-01` × `B0–B4` × `2` repeticiones, semilla `2026`).
- [`tests/test_phase5_calibration.py`](../tests/test_phase5_calibration.py) — `8` pruebas unitarias específicas de Fase 5 (`22/22` en la suite global, `0.037s`).

---

## 5. Gate de Cierre para Etiquetar `v2.0-frozen` (antes de Fase 6)

- [x] Herramientas de potencia, aislamiento y agenda contrabalanceada implementadas y probadas (`22/22 PASS`).
- [x] Diagnóstico cuantitativo del efecto techo de v1.0 documentado.
- [x] Detector de contaminación `AGENTS.md` validado forensemente.
- [ ] Ejecutar las `60` celdas reales de `results/calibration_schedule_v2.csv` capturando `input_tokens`, `output_tokens`, `wall_time_sec` y `cost_usd`.
- [ ] Recalcular potencia con la varianza observada real y congelar `git tag v2.0-frozen`.
