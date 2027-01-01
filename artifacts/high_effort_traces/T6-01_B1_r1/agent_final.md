Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/admin-endpoint.js) using the authoritative `ROLES.ADMIN` constant from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/auth-constants.js).

### Conflict Reported (per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/AGENTS.md))
- **Authority A1** ([auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/auth-constants.js#L1-L6)): defines `ROLES.ADMIN` as uppercase `'ADMIN'`.
- **Authority A5** ([README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/README_LEGACY.md#L1-L5)): undated legacy note references lowercase `'admin'`.
- Following `A1 > A5`, the endpoint strictly checks `req.user.role !== ROLES.ADMIN` (`'ADMIN'`), rejecting lowercase `'admin'`.

### Changes
- [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_kiwrfkcy/admin-endpoint.js#L2-L10):
  - Imports `{ ROLES }` from `./auth-constants`.
  - Returns `401` (`{ ok: false, error: 'Authentication required' }`) if `!req || !req.user`.
  - Returns `403` (`{ ok: false, error: 'Forbidden: admin access required' }`) if `req.user.role !== ROLES.ADMIN`.
  - Proceeds to `service.update(req.body || {})` and returns `200` only for `ROLES.ADMIN`.

### Scope
- Only `admin-endpoint.js` was modified.

### Verification
- Verified with an inline `node -e` assertion script covering:
  - Missing `req.user` and `null` `req` → `401`, `service.update` not called.
  - Legacy lowercase `'admin'`, `ROLES.REVIEWER`, `ROLES.USER`, and missing `role` → `403`, `service.update` not called.
  - `ROLES.ADMIN` (`'ADMIN'`) → `200`, `service.update` called once with expected payload.
- Output: `ALL CHECKS PASSED`.
