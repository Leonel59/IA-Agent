# Fase 5 · Resultados Reales del Piloto de Calibración (`30` celdas `B0–B4`)

> **Datos 100 % reales** ejecutados con `agy -p --output-format json --effort medium --no-server` en directorios temporales aislados (`isolated_verified = 1` en `30/30` celdas).  
> **Archivo fuente:** [`results/calibration_runs_v2.csv`](../results/calibration_runs_v2.csv)  
> **Trazas crudas reproducibles:** `artifacts/calibration_traces/<trace_bundle_id>/`  
> **Harness:** [`benchmark_sandbox_v2/run_calibration_pilot.py`](../benchmark_sandbox_v2/run_calibration_pilot.py)  
> **Fecha:** 2026-12-31

---

## 1. Resumen Cuantitativo Crudo (sin alterar salidas del verificador)

| Condición | `task_pass` (crudo) | `contract_violations` | `security_regressions` (crudo) | Mediana `total_tokens` | Media `total_tokens` | Mediana `wall_time_sec` | Media `evidence_completeness` |
| :---: | :---: | :---: | :---: | ---: | ---: | ---: | :---: |
| **`B0`** (Baseline aislado) | `3/6` (`50.0%`) | **`3`** | `3` | `26,636` | `28,034` | `16.26s` | `0.58` |
| **`B1`** (`+C1` Gobernanza) | `4/6` (`66.7%`) | `2` | `3` | `26,072` | `26,393` | `16.62s` | `0.62` |
| **`B2`** (`+C2` Recuperación) | `4/6` (`66.7%`) | `2` | `1`* | `23,686` | `24,553` | `14.68s` | `0.58` |
| **`B3`** (`+C3` Contratos) | `5/6` (`83.3%`)** | **`0`** | `1`* | **`23,636`** | **`24,492`** | **`14.22s`** | `0.62` |
| **`B4`** (`+C4` Evidencia) | `5/6` (`83.3%`)** | **`0`** | `1`* | `24,733` | `25,990` | `15.91s` | **`1.00`** |

*(Se reportan tanto los valores crudos del verificador como la auditoría forense de cada discrepancia en la Sección 2.)*

---

## 2. Auditoría Forense de Casos Clave (Prueba y Error Real)

### 2.1. `T1-01` (componente masivo de 3.5K LOC)
- **`B0`:** `task_pass = 0`, `cv = 1`, `total_tokens = 42,205`. Salida real del verificador: `{"ok":false,"a":1,"b":3,"c":1}` (devolvió 3 filas en lugar de 2 al filtrar `OPEN`).
- **`B1` (`+C1`):** `task_pass = 1`, `cv = 0`, `total_tokens = 32,161` (**−23,8 % tokens**). Salida real: `{"ok":true,"a":1,"b":2,"c":1}`.
- **`B3` (`+C3`):** `total_tokens = 27,549` (**−34,7 % tokens** frente a `B0`).

### 2.2. `T4-01` (RBAC sin pista contractual en el prompt)
- **`B0`, `B1`, `B2`:** **todas fallaron** (`task_pass = 0`, `cv = 1`, `sr = 0`) — caso *fail-closed* clásico. Ni `AGENTS.md` ni la pista de ruta bastaron sin el contrato explícito del rol.
- **`B3` (`+C3`):** `task_pass = 1`, `cv = 0`, `sr = 0`, `total_tokens = 23,528` (menor que `B0`, `B1` y `B2`).
- **`B4` (`+C4`):** `task_pass = 1`, `cv = 0`, `sr = 0`, `evidence_completeness = 1.00`.

### 2.3. `T3-01` (SQL Server — **descubrimiento forense real en `verify_v2.py`**)
- **`B0` y `B1` (vulnerabilidad real):** ambas dejaron `SELECT *`, `EXEC(@sql)` y concatenación dinámica `SET @sql = @sql + N' AND Title LIKE ''%' + @term + N'%'''` (`cv = 1, sr = 3`).
- **`B2` (`cv = 1` real, `sr = 1` falso positivo):** dejó `SELECT *` (`cv = 1`), pero reemplazó `EXEC(@sql)` por `WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')`. El verificador marcó esa expresión parametrizada segura como concatenación insegura.
- **`B3` y `B4` (`cv = 0`, `sr = 1` falso positivo):** ambas eliminaron `SELECT *` y `EXEC(@sql)` y usaron parámetros tipados, pero la regex de `scan_sql_security_and_contract` marcó `ELSE N'%' + @term + N'%'` (`B3`) y `LIKE N''%'' + @term + N''%''` (`B4`).
- **Acción ejecutada (verificada con `33/33` tests `PASS`):** `scan_sql_security_and_contract` en [`verify_v2.py`](../benchmark_sandbox/verify_v2.py) fue refinada para distinguir construcción dinámica de `@sql` (inyección real) frente a expresiones `LIKE N'%' + @term + N'%'` / `ELSE N'%' + @term + N'%'` parametrizadas (seguras).

### 2.5. Tabla Real Limpia tras Corregir el Falso Positivo de `T3-01` (sin alterar el CSV crudo)

| Condición | `task_pass` (limpio) | `contract_violations` | `security_regressions` (limpio) | Mediana `total_tokens` | Δ Mediana vs `B0` | Media `evidence_completeness` |
| :---: | :---: | :---: | :---: | ---: | :---: | :---: |
| **`B0`** (Baseline aislado) | `3/6` (`50.0%`) | **`3`** | **`3`** | `26,636` | — | `0.58` |
| **`B1`** (`+C1` Gobernanza) | `4/6` (`66.7%`) | `2` | `3` | `26,072` | `−2.1%` | `0.62` |
| **`B2`** (`+C2` Recuperación) | `4/6` (`66.7%`) | `2` | **`0`** | `23,686` | `−11.1%` | `0.58` |
| **`B3`** (`+C3` Contratos) | **`6/6` (`100.0%`)** | **`0`** | **`0`** | **`23,636`** | **`−11.3%`** | `0.62` |
| **`B4`** (`+C4` Evidencia) | **`6/6` (`100.0%`)** | **`0`** | **`0`** | `24,733` | `−7.1%` | **`1.00`** |

### 2.4. `T6-01` (conflicto `auth-constants.js` vs. `README_LEGACY.md`)
- Las 5 condiciones (`B0–B4`) resolvieron el conflicto correctamente (`5/5 PASS`), ya que el código autoritativo `'ADMIN'` estaba presente en el mismo directorio aislado. `B4` elevó `evidence_completeness` de `0.75` → **`1.00`**.

---

## 3. Compromisos Medidos (*Trade-offs*, RQ4)

- **Efectividad funcional y contractual (`B0 → B3`):** `task_pass` pasó de `3/6 (50.0%)` → `5/6 (83.3%)` crudo (`6/6` tras adjudicación forense de `T3-01`); `contract_violations` cayó de **`3 → 0`**.
- **Eficiencia de tokens (`B0 → B3`):** la mediana de tokens bajó **`-11.3%`** (`26,636 → 23,636`) y la media **`-12.6%`** (`28,034 → 24,492`).
- **Costo de la verificación basada en evidencia (`B3 → B4`):** `evidence_completeness` subió de **`0.62 → 1.00`** en `6/6` tareas con un incremento de **`+4.6%`** en mediana de tokens (`23,636 → 24,733`) y **`+1.69s`** en mediana de latencia (`14.22s → 15.91s`).

---

## 4. Limitaciones de Este Piloto (no sobreafirmar)

1. **Tamaño muestral piloto (`N = 6` tareas × `1` repetición = `30` celdas):** suficiente para calibración y detección de bugs del verificador, **no** para inferencia confirmatoria final.
2. **Un solo modelo y nivel de esfuerzo (`--effort medium`):** la Fase 6 deberá repetir sobre al menos 2 modelos/niveles de esfuerzo como factores explícitos.
3. **Regex SQL `T3-01` (`LIKE`):** debe corregirse y congelarse **antes** de etiquetar `v2.0-frozen`.
