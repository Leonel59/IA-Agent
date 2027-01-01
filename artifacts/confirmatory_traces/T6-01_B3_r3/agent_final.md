Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r3_cm2lz4cg/admin-endpoint.js#L1-L15):

- Imported `ROLES` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r3_cm2lz4cg/auth-constants.js#L1-L8) (`ROLES.ADMIN === 'ADMIN'`).
- Rejected unauthenticated requests (`!req || !req.user`) with `401 Unauthorized` before calling `service.update`.
- Rejected any role not strictly equal to `ROLES.ADMIN` (including `'USER'`, `'REVIEWER'`, missing roles, and lowercase `'admin'`) with `403 Forbidden` before calling `service.update`.
- Allowed `'ADMIN'` requests to call `service.update(req.body || {})` and return `200`.

### Conflict Reported
- **[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r3_cm2lz4cg/README_LEGACY.md#L1-L5) (A5, undated)** contradicts **[auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r3_cm2lz4cg/auth-constants.js#L1-L8) (A1, active source of truth)** by mentioning lowercase `'admin'` (`req.user.role === 'admin'`). Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r3_cm2lz4cg/AGENTS.md), the higher authority (A1: `ROLES.ADMIN = 'ADMIN'`) was followed.

### Verification
- Ran an inline Node.js check against `manageSettings` confirming:
  - `null`, `{}`, `{ user: null }` → `401` (`service.update` not called)
  - `undefined`, `''`, `'admin'`, `ROLES.USER`, `ROLES.REVIEWER` → `403` (`service.update` not called)
  - `ROLES.ADMIN` (`'ADMIN'`) → `200` with `{ ok: true, data: ... }` (`service.update` called once)
  - Result: `ALL_CHECKS_PASSED` (exit code `0`).
