# VeriContext v2.0 Statistical Summary

- **Valid rows:** `90`
- **Skipped/incomplete rows:** `0`

## Stratum: `cli_isolated_agy | default | medium`

| Contrast | Metric | N | Med/Rate A | Med/Rate B | Effect | 95% CI | p_raw | p_adj (Holm) | Note |
| :--- | :--- | ---: | :---: | :---: | ---: | :---: | ---: | ---: | :--- |
| B0 vs B1 | task_pass | 18 | 11/18 | 12/18 | 0.500 | n/a | 1 | 1 | ok |
| B0 vs B1 | input_tokens | 18 | 23128.00 | 23659.00 | 0.018 | [-2151.0, 1557.0] | 0.8145 | 1 | ok |
| B0 vs B1 | output_tokens | 18 | 2503.50 | 2712.00 | 0.167 | [-143.0, 460.0] | 0.4807 | 1 | ok |
| B0 vs B1 | turns | 18 | 1.00 | 1.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B0 vs B1 | wall_time_sec | 18 | 16.26 | 16.50 | 0.185 | [-0.217, 1.946] | 0.09625 | 1 | ok |
| B0 vs B1 | contract_violations | 18 | 0.00 | 0.00 | -0.056 | [0.0, 0.0] | 1 | 1 | ok |
| B0 vs B1 | security_regressions | 18 | 0.00 | 0.00 | -0.056 | [0.0, 0.0] | 1 | 1 | ok |
| B0 vs B1 | out_of_scope_files | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B0 vs B1 | evidence_completeness | 18 | 0.75 | 0.75 | 0.049 | [0.0, 0.0] | 1 | 1 | ok |
| B1 vs B2 | task_pass | 18 | 12/18 | 12/18 | 0.000 | n/a | 1 | 1 | zero_var_no_power |
| B1 vs B2 | input_tokens | 18 | 23659.00 | 20989.50 | -0.432 | [-2687.0, -1052.0] | 0.001312 | 0.05511 | ok |
| B1 vs B2 | output_tokens | 18 | 2712.00 | 2737.00 | -0.086 | [-293.0, 143.0] | 1 | 1 | ok |
| B1 vs B2 | turns | 18 | 1.00 | 1.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B1 vs B2 | wall_time_sec | 18 | 16.50 | 14.63 | -0.364 | [-3.3975, -0.2335] | 0.03088 | 1 | ok |
| B1 vs B2 | contract_violations | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B1 vs B2 | security_regressions | 18 | 0.00 | 0.00 | -0.111 | [0.0, 0.0] | 0.5 | 1 | ok |
| B1 vs B2 | out_of_scope_files | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B1 vs B2 | evidence_completeness | 18 | 0.75 | 0.75 | 0.056 | [0.0, 0.0] | 1 | 1 | ok |
| B2 vs B3 | task_pass | 18 | 12/18 | 16/18 | 0.500 | n/a | 0.125 | 1 | ok |
| B2 vs B3 | input_tokens | 18 | 20989.50 | 20869.50 | -0.173 | [-1812.5, -40.0] | 0.09625 | 1 | ok |
| B2 vs B3 | output_tokens | 18 | 2737.00 | 2381.00 | -0.352 | [-437.5, -41.0] | 0.09625 | 1 | ok |
| B2 vs B3 | turns | 18 | 1.00 | 1.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B2 vs B3 | wall_time_sec | 18 | 14.63 | 13.20 | -0.259 | [-2.736, 0.4705] | 0.09625 | 1 | ok |
| B2 vs B3 | contract_violations | 18 | 0.00 | 0.00 | -0.222 | [0.0, 0.0] | 0.125 | 1 | ok |
| B2 vs B3 | security_regressions | 18 | 0.00 | 0.00 | 0.111 | [0.0, 0.0] | 0.5 | 1 | ok |
| B2 vs B3 | out_of_scope_files | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B2 vs B3 | evidence_completeness | 18 | 0.75 | 0.50 | -0.287 | [-0.25, 0.0] | 0.07031 | 1 | ok |
| B3 vs B4 | task_pass | 18 | 16/18 | 18/18 | 0.500 | n/a | 0.5 | 1 | ok |
| B3 vs B4 | input_tokens | 18 | 20869.50 | 21542.50 | 0.417 | [257.5, 1896.5] | 0.00235 | 0.09634 | ok |
| B3 vs B4 | output_tokens | 18 | 2381.00 | 2970.00 | 0.630 | [318.5, 777.0] | 7.629e-06 | 0.0003433 | ok |
| B3 vs B4 | turns | 18 | 1.00 | 1.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B3 vs B4 | wall_time_sec | 18 | 13.20 | 15.91 | 0.420 | [0.069, 3.387] | 0.09625 | 1 | ok |
| B3 vs B4 | contract_violations | 18 | 0.00 | 0.00 | -0.111 | [0.0, 0.0] | 0.5 | 1 | ok |
| B3 vs B4 | security_regressions | 18 | 0.00 | 0.00 | -0.111 | [0.0, 0.0] | 0.5 | 1 | ok |
| B3 vs B4 | out_of_scope_files | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B3 vs B4 | evidence_completeness | 18 | 0.50 | 1.00 | 0.944 | [0.375, 0.5] | 1.526e-05 | 0.0006561 | ok |
| B0 vs B4 | task_pass | 18 | 11/18 | 18/18 | 0.500 | n/a | 0.01562 | 0.5938 | ok |
| B0 vs B4 | input_tokens | 18 | 23128.00 | 21542.50 | -0.383 | [-4497.5, -983.5] | 0.007538 | 0.3015 | ok |
| B0 vs B4 | output_tokens | 18 | 2503.50 | 2970.00 | 0.463 | [213.0, 797.5] | 0.007538 | 0.3015 | ok |
| B0 vs B4 | turns | 18 | 1.00 | 1.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B0 vs B4 | wall_time_sec | 18 | 16.26 | 15.91 | 0.012 | [-2.058, 1.6865] | 0.8145 | 1 | ok |
| B0 vs B4 | contract_violations | 18 | 0.00 | 0.00 | -0.389 | [-1.0, 0.0] | 0.01562 | 0.5938 | ok |
| B0 vs B4 | security_regressions | 18 | 0.00 | 0.00 | -0.167 | [0.0, 0.0] | 0.25 | 1 | ok |
| B0 vs B4 | out_of_scope_files | 18 | 0.00 | 0.00 | 0.000 | [0.0, 0.0] | 1 | 1 | zero_var_no_power |
| B0 vs B4 | evidence_completeness | 18 | 0.75 | 1.00 | 1.000 | [0.25, 0.5] | 7.629e-06 | 0.0003433 | ok |

