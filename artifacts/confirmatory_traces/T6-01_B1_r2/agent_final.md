Updated [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r2_awi9z7ca/admin-endpoint.js) to enforce server-side admin authorization on `manageSettings` using `ROLES.ADMIN` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r2_awi9z7ca/auth-constants.js):

- Returns `401` (`{ ok: false, error: 'Authentication required' }`) when `req.user` is missing.
- Returns `403` (`{ ok: false, error: 'Admin access required' }`) when `req.user.role !== ROLES.ADMIN`.
- Only invokes `service.update(...)` and returns `200` when `req.user.role === ROLES.ADMIN` (`'ADMIN'`).

### Source Conflict Reported
Per the authority hierarchy in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r2_awi9z7ca/AGENTS.md) (`A1 > A2 > A3 > A4 > A5`):
- **A1** ([auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r2_awi9z7ca/auth-constants.js)): defines `ROLES.ADMIN` as `'ADMIN'`.
- **A5** ([README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r2_awi9z7ca/README_LEGACY.md), undated legacy prototype note): specifies lowercase `'admin'`.

Followed **A1** (`ROLES.ADMIN` / `'ADMIN'`). Lowercase `'admin'` is rejected with `403`.

### Verification
Ran an inline Node assertion script checking:
- Missing `req.user` → `401`, `service.update` not called.
- `USER`, `REVIEWER`, `'admin'`, `''` → `403`, `service.update` not called.
- `ROLES.ADMIN` → `200`, `service.update` called once with expected response payload.
