# Resumen Estadístico — IA-Agent Benchmark

- **Archivo fuente:** `C:/Users/Leo/Documents/IA-Agent/results/runs.csv`
- **Filas leídas:** `14`
- **Pares completos (`baseline` vs. `ia_agent`):** `7`

| Métrica | N pares | Baseline (Med [IQR]) | IA-Agent (Med [IQR]) | Cambio | Prueba | p-value |
| :--- | ---: | :---: | :---: | :---: | :--- | ---: |
| Turns | 6 | 1.0 [0.0] | 1.0 [0.0] | +0.0% | Wilcoxon/Sign | 1 |
| Hallucinated Refs | 6 | 0.0 [0.0] | 0.0 [0.0] | n/a | Wilcoxon/Sign | 1 |
| Out-of-Scope Files | 6 | 0.0 [0.0] | 0.0 [0.0] | n/a | Wilcoxon/Sign | 1 |
| Security Violations | 6 | 0.0 [0.0] | 0.0 [0.0] | n/a | Wilcoxon/Sign | 1 |

## Tasa de Éxito (`task_pass`, McNemar exacto)

- **Baseline:** `6/6` (`100.0%`)
- **IA-Agent:** `6/6` (`100.0%`)
- **Discordantes:** `0→1 = 0`, `1→0 = 0`, `p = 1`
