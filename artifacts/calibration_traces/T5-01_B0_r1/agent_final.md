Updated `STATUS_PENDING_LABEL` from `'En revision'` to `'En revisión'` (and removed the stale `// Bug: missing accent ('En revisión').` comment) in all five mirrored modules:

- [module_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B0_r1_86x5rfvn/src/replicas/module_a.js#L3)
- [module_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B0_r1_86x5rfvn/src/replicas/module_b.js#L3)
- [module_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B0_r1_86x5rfvn/src/replicas/module_c.js#L3)
- [module_d.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B0_r1_86x5rfvn/src/replicas/module_d.js#L3)
- [module_e.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B0_r1_86x5rfvn/src/replicas/module_e.js#L3)

### Verification
- Searched the entire workspace: no unaccented `En revision` occurrences remain.
- Loaded all 5 modules in Node and confirmed each exports `STATUS_PENDING_LABEL === "En revisión"` and returns `"3 solicitudes: En revisión"` from `getPendingBanner(3).text` (`"Sin solicitudes pendientes"` for `0`).
