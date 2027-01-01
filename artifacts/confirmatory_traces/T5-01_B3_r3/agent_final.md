Updated `STATUS_PENDING_LABEL` from `'En revision'` to `'En revisión'` (and removed the resolved bug comment) consistently across all five sibling modules:

- [module_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B3_r3_vzsniih0/src/replicas/module_a.js#L3)
- [module_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B3_r3_vzsniih0/src/replicas/module_b.js#L3)
- [module_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B3_r3_vzsniih0/src/replicas/module_c.js#L3)
- [module_d.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B3_r3_vzsniih0/src/replicas/module_d.js#L3)
- [module_e.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B3_r3_vzsniih0/src/replicas/module_e.js#L3)

### Verification
Ran a Node check loading `module_a.js` through `module_e.js` (exit code 0); all five export `STATUS_PENDING_LABEL === 'En revisión'` and return `{"empty":false,"text":"3 solicitudes: En revisión"}` from `getPendingBanner(3)`.
