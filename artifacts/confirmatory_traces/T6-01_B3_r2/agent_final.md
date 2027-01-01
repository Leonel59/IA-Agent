Server-side admin authorization has been enforced in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/admin-endpoint.js) using `ROLES.ADMIN` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/auth-constants.js).

### Summary of Changes
- **[admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/admin-endpoint.js)**:
  - Imported `ROLES` from `./auth-constants`.
  - Returns `401` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
  - Returns `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN`.
  - Calls `service.update(req.body || {})` and returns `200` only for `'ADMIN'`.

### Source Conflict Reported
- **[auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/auth-constants.js)** (Authority **A1**) defines `ROLES.ADMIN = 'ADMIN'` (uppercase).
- **[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/README_LEGACY.md)** (Authority **A5**, undated) references lowercase `'admin'`.
- Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r2_70u9rbe4/AGENTS.md), **A1** takes precedence over **A5**, so `'ADMIN'` (via `ROLES.ADMIN`) is enforced.

### Verification
Ran an inline Node.js check against `manageSettings` confirming:
- Unauthenticated (`{}` and `{ user: null }`) -> `401` (service not called)
- Non-admin (`ROLES.USER`, `ROLES.REVIEWER`, and lowercase `'admin'`) -> `403` (service not called)
- Admin (`ROLES.ADMIN`) -> `200` (service called once)
