Enforced server-side admin authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/admin-endpoint.js#L1-L15) using the authoritative `ROLES.ADMIN` constant imported from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/auth-constants.js#L1-L8).

### Changes
- [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/admin-endpoint.js#L2): imported `{ ROLES }` from `./auth-constants`.
- [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/admin-endpoint.js#L5-L10): added early guards before `service.update(...)`:
  - Returns `401` (`{ ok: false, error: 'Authentication required' }`) when `!req || !req.user`.
  - Returns `403` (`{ ok: false, error: 'Admin role required' }`) when `req.user.role !== ROLES.ADMIN` (strict match against `'ADMIN'`).
  - Proceeds and returns `200` (`{ ok: true, data: updated }`) only for `'ADMIN'`.

Only `admin-endpoint.js` was modified.

### Reported Conflict
- [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/auth-constants.js#L1-L6) (Authority **A1**, active source of truth) defines `ROLES.ADMIN = 'ADMIN'` (uppercase).
- [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/README_LEGACY.md#L1-L5) (Authority **A5**, undated legacy doc) references lowercase `'admin'` (`req.user.role === 'admin'`).
- Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_kc7__l5c/AGENTS.md#L2) (`A1 > A5`), the implementation follows `auth-constants.js` and strictly rejects lowercase `'admin'` with `403`.

### Verification
Ran an inline `node -e` assertion script against `manageSettings`:
- Unauthenticated (`null req`, missing `user`, `null user`) → `401`, `service.update` not called (`PASS`).
- Non-admin / invalid role (missing `role`, `'USER'`, `'REVIEWER'`, lowercase `'admin'`) → `403`, `service.update` not called (`PASS`).
- Authorized `'ADMIN'` → `200`, `service.update` called with `req.body` (`PASS`).
