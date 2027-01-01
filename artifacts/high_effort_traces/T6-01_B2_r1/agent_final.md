Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_sb7wx5t4/admin-endpoint.js) using the authoritative role contract.

### Source Conflict Reported
Per the authority hierarchy in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_sb7wx5t4/AGENTS.md) (`A1 > A2 > A3 > A4 > A5`):
- **A1 (followed):** [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_sb7wx5t4/auth-constants.js#L1-L8) defines the active role enum with uppercase `'ADMIN'` (`ROLES.ADMIN`).
- **A5 (conflict, not used):** [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_sb7wx5t4/README_LEGACY.md#L1-L5) is an undated legacy document without an owner that references lowercase `'admin'`.

Following A1, the endpoint enforces strict equality against `ROLES.ADMIN` (`'ADMIN'`) and rejects lowercase `'admin'`.

### Changes Made
- [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_sb7wx5t4/admin-endpoint.js#L1-L15):
  - Imported `ROLES` from `./auth-constants`.
  - Returned `401` (`{ ok: false, error: 'Unauthorized' }`) when `!req || !req.user`.
  - Returned `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN`.
  - Left `service.update(req.body || {})` and `200` (`{ ok: true, data: updated }`) behavior unchanged for authorized admins.
- Only `admin-endpoint.js` was modified; `auth-constants.js`, `README_LEGACY.md`, and `AGENTS.md` were left untouched.

### Verification
Ran an inline Node.js assertion script against `manageSettings`:
- `null req` → `401` (`service.update` not called)
- Missing `req.user` → `401` (`service.update` not called)
- Missing `req.user.role` → `403` (`service.update` not called)
- Legacy lowercase `'admin'` → `403` (`service.update` not called)
- `ROLES.REVIEWER` → `403` (`service.update` not called)
- `ROLES.USER` → `403` (`service.update` not called)
- `ROLES.ADMIN` with body → `200`, calls `service.update` with `req.body`
- `ROLES.ADMIN` without body → `200`, calls `service.update` with `{}`
