Updated `STATUS_PENDING_LABEL` from `'En revision'` to `'En revisión'` across all five sibling modules in `src/replicas/` (and removed the obsolete bug comment on line 3).

### Verification Report (C4)
1. **Files modified**
   - [module_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B4_r3_lch_kq91/src/replicas/module_a.js#L3)
   - [module_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B4_r3_lch_kq91/src/replicas/module_b.js#L3)
   - [module_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B4_r3_lch_kq91/src/replicas/module_c.js#L3)
   - [module_d.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B4_r3_lch_kq91/src/replicas/module_d.js#L3)
   - [module_e.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T5-01_B4_r3_lch_kq91/src/replicas/module_e.js#L3)

2. **Conflicts / assumptions detected**
   - No conflicts detected; all 5 files matched the exact bug described in the C3 contract and contained no other occurrences of `En revision`.
   - Removed the stale inline comment `// Bug: missing accent ('En revisión').` on line 3 alongside the fix.

3. **Verification command & actual result**
   - Command:
     ```powershell
     node -e "const assert = require('assert'); for (const s of ['a','b','c','d','e']) { const m = require('./src/replicas/module_' + s + '.js'); assert.strictEqual(m.STATUS_PENDING_LABEL, 'En revisión', s + ' label'); assert.deepStrictEqual(m.getPendingBanner(3), { empty: false, text: '3 solicitudes: En revisión' }, s + ' banner(3)'); assert.deepStrictEqual(m.getPendingBanner(0), { empty: true, text: 'Sin solicitudes pendientes' }, s + ' banner(0)'); console.log(s, 'OK:', m.MODULE_NAME, m.STATUS_PENDING_LABEL); }" ; Select-String -Path 'src/replicas/*.js' -Pattern 'En revision'
     ```
   - Result: Exit code `0`, no matches from `Select-String`, output:
     ```text
     a OK: Centro A En revisión
     b OK: Centro B En revisión
     c OK: Centro C En revisión
     d OK: Centro D En revisión
     e OK: Centro E En revisión
     ```

4. **Remaining limitation / unverified risk**
   - No repository test suite or `package.json` is present in the workspace, so verification was performed with a direct Node.js assertion script.
   - Any external consumers outside this workspace that compare strictly against `'En revision'` were not present to verify.
