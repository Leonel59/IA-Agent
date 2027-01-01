Updated [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r3_z2k3156r/admin-endpoint.js) to enforce server-side admin authorization before calling `service.update`:

- Imports `ROLES` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r3_z2k3156r/auth-constants.js).
- Returns `401 Unauthorized` when `req` or `req.user` is missing.
- Returns `403 Forbidden` when `req.user.role !== ROLES.ADMIN` (`'ADMIN'`).

### Authority Conflict Reported
Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r3_z2k3156r/AGENTS.md), active source code (A1) takes precedence over undated/deprecated docs (A5):
- **A1** ([auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r3_z2k3156r/auth-constants.js#L1-L6)): defines `ROLES.ADMIN` as uppercase `'ADMIN'`.
- **A5** ([README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r3_z2k3156r/README_LEGACY.md#L1-L5)): undated legacy notes mention lowercase `'admin'`.

Followed A1 (`ROLES.ADMIN`) and left other files unchanged.

### Verification
Ran a quick Node.js assertion check against `manageSettings` confirming:
- Missing `req.user` → `401` (service not called)
- `'admin'`, `ROLES.USER`, `ROLES.REVIEWER` → `403` (service not called)
- `ROLES.ADMIN` → `200` with `{ ok: true, data }` (service called once)
