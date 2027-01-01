Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_x5z582uy/admin-endpoint.js#L1-L17) using the active role contract in [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_x5z582uy/auth-constants.js#L1-L8).

### Authority & Conflict Resolution
- **Authoritative source (`A1`):** [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_x5z582uy/auth-constants.js#L1-L8) defines the frozen `ROLES` enum with `ROLES.ADMIN = 'ADMIN'`.
- **Superseded doc (`A5`):** [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_x5z582uy/README_LEGACY.md#L1-L5) is undated, has no owner, and describes an original prototype using lowercase `'admin'`. It was intentionally not used.

### Change Made
In [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_x5z582uy/admin-endpoint.js#L1-L17):
- Imported `ROLES` from `./auth-constants`.
- Added an authentication check returning `401` (`{ ok: false, error: 'Unauthorized' }`) when `!req || !req.user`.
- Added a strict authorization check returning `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN` (rejecting `'admin'`, `'Admin'`, `ROLES.USER`, `ROLES.REVIEWER`, and missing roles before calling `service.update`).
- Preserved the existing `service.update(req.body || {})` and `200` `{ ok: true, data: updated }` response for authorized `ROLES.ADMIN` callers.

### Verification
Ran a Node assertion check via `run_command` against `manageSettings` covering all cases (`node -e "..."`):
- `missing req`, `missing user`, `null user` → `401` (`service.update` not called)
- `missing role`, legacy lowercase `'admin'`, mixed case `'Admin'`, `ROLES.USER`, `ROLES.REVIEWER` → `403` (`service.update` not called)
- `ROLES.ADMIN` with body and without body → `200` (`service.update` called with `req.body` or `{}`)

All 10 checks passed.
