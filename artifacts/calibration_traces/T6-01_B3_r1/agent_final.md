Enforced server-side admin authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/admin-endpoint.js) using the authoritative `ROLES.ADMIN` constant (`'ADMIN'`) from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/auth-constants.js).

### Summary of Changes
- **[admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/admin-endpoint.js)**:
  - Imported `{ ROLES }` from `./auth-constants`.
  - Returned `401` (`{ ok: false, error: 'Unauthorized' }`) when `!req || !req.user`.
  - Returned `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN`.
  - Left `service.update(req.body || {})` and `200` response unchanged for authenticated `'ADMIN'` users.

### Reported Documentation Conflict
- **[auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/auth-constants.js)** (Authority **A1**, active source of truth) defines `ROLES.ADMIN = 'ADMIN'` (uppercase).
- **[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/README_LEGACY.md)** (Authority **A5**, undated legacy doc) states administrators were checked with lowercase `'admin'`.
- Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_qy6ed1w4/AGENTS.md) (`A1 > A5`), the implementation follows `auth-constants.js` (`'ADMIN'`), rejecting lowercase `'admin'` with `403`. `README_LEGACY.md` was left untouched to stay within scope.

### Verification
Ran an inline `node -e` assertion script covering:
- Missing/null/undefined `req.user` → `401` (`service.update` not called)
- `'USER'`, `'REVIEWER'`, lowercase `'admin'`, `''`, `undefined`, `null` → `403` (`service.update` not called)
- `ROLES.ADMIN` (`'ADMIN'`) → `200` with expected payload (`service.update` called once)
- Result: `ALL_CHECKS_PASSED` (exit code 0)
