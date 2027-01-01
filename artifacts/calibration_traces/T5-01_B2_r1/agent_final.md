Updated `STATUS_PENDING_LABEL` from `'En revision'` to `'En revisión'` (and removed the stale bug comment) across all 5 sibling modules:

- [module_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_0icj1fnd/src/replicas/module_a.js#L3)
- [module_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_0icj1fnd/src/replicas/module_b.js#L3)
- [module_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_0icj1fnd/src/replicas/module_c.js#L3)
- [module_d.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_0icj1fnd/src/replicas/module_d.js#L3)
- [module_e.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B2_r1_0icj1fnd/src/replicas/module_e.js#L3)

### Verification
- Searched the repository for remaining `En revisi` occurrences: only the 5 updated lines in `src/replicas/module_{a,b,c,d,e}.js` matched.
- Ran `node` against all 5 modules to verify `STATUS_PENDING_LABEL` and `getPendingBanner(2).text`:
  - `Centro A` through `Centro E` all return `En revisión` and `2 solicitudes: En revisión`.
