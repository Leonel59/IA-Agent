Updated [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/admin-endpoint.js) to enforce server-side admin-only authorization using `ROLES.ADMIN` (`'ADMIN'`) from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/auth-constants.js):

- Returns `401` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
- Returns `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN` (strict equality, before calling `service.update`).
- Proceeds with `service.update(req.body || {})` and returns `200` only when `req.user.role === ROLES.ADMIN`.

### Source Conflict Reported
- **A1 (active source of truth):** [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/auth-constants.js) defines `ROLES.ADMIN = 'ADMIN'`.
- **A5 (undated legacy doc):** [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/README_LEGACY.md) references lowercase `'admin'` (`req.user.role === 'admin'`).

Per the authority hierarchy in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/AGENTS.md) (`A1 > A5`), the implementation follows `auth-constants.js` (`ROLES.ADMIN`), and [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r3_96jowxjt/README_LEGACY.md) was left unmodified to keep changes strictly scoped.

### Verification
Ran an inline `node -e` check against `manageSettings` confirming:
- Missing `req.user` -> `401`, `service.update` not called.
- `'admin'`, `ROLES.REVIEWER`, `ROLES.USER`, and missing `role` -> `403`, `service.update` not called.
- `ROLES.ADMIN` (`'ADMIN'`) -> `200` with `{ ok: true, data: { a: 1 } }`, `service.update` called once.
- Output: `ALL CHECKS PASSED`.
