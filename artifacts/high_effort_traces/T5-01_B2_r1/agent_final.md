Updated `STATUS_PENDING_LABEL` from `'En revision'` to `'En revisión'` (and removed the stale inline bug comment) across all 5 mirrored operational modules:

- [module_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_p5_uf05c/src/replicas/module_a.js#L3)
- [module_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_p5_uf05c/src/replicas/module_b.js#L3)
- [module_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_p5_uf05c/src/replicas/module_c.js#L3)
- [module_d.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_p5_uf05c/src/replicas/module_d.js#L3)
- [module_e.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_p5_uf05c/src/replicas/module_e.js#L3)

### Verification
- Workspace-wide search confirmed no remaining occurrences of `revision` without the accent; all 5 matches now read `const STATUS_PENDING_LABEL = 'En revisión';`.
- Loaded all 5 modules in Node and confirmed `STATUS_PENDING_LABEL === 'En revisi\u00f3n'`, `getPendingBanner(2)` returns `{ empty: false, text: "2 solicitudes: En revisión" }`, and `getPendingBanner(0)` returns `{ empty: true, text: "Sin solicitudes pendientes" }` for Centro A–E.
