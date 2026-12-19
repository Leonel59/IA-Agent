# Resumen Estadístico — IA-Agent Benchmark

- **Archivo fuente:** `C:/Users/Leo/Documents/IA-Agent/results/runs.csv`
- **Filas leídas:** `26`
- **Pares completos (`baseline` vs. `ia_agent`):** `13`

| Métrica | N pares | Baseline (Med [IQR]) | IA-Agent (Med [IQR]) | Cambio | Prueba | p-value |
| :--- | ---: | :---: | :---: | :---: | :--- | ---: |
| Turns | 12 | 1.0 [0.0] | 1.0 [0.0] | +0.0% | Wilcoxon/Sign | 1 |
| Hallucinated Refs | 12 | 0.0 [0.0] | 0.0 [0.0] | n/a | Wilcoxon/Sign | 1 |
| Out-of-Scope Files | 12 | 0.0 [0.0] | 0.0 [0.0] | n/a | Wilcoxon/Sign | 1 |
| Security Violations | 12 | 0.0 [0.0] | 0.0 [0.0] | n/a | Exact sign test | 1 |

## Tasa de Éxito (`task_pass`, McNemar exacto)

- **Baseline:** `12/12` (`100.0%`)
- **IA-Agent:** `11/12` (`91.7%`)
- **Discordantes:** `0→1 = 0`, `1→0 = 1`, `p = 1`
