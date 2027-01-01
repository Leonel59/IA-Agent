Server-side admin authorization has been added to [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/admin-endpoint.js):

- Imports `ROLES` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/auth-constants.js).
- Returns `401` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
- Returns `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN`.
- Proceeds to `service.update(req.body || {})` and returns `200` only for `ROLES.ADMIN` (`'ADMIN'`).

### Authority Conflict Reported
- **A1 (followed):** [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/auth-constants.js#L2-L6) defines `ROLES.ADMIN` as `'ADMIN'`.
- **A5 (ignored):** [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/README_LEGACY.md#L5) (undated legacy doc) references lowercase `'admin'`.

Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/AGENTS.md), the A1 source (`ROLES.ADMIN`) was used and only [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_p3i0321m/admin-endpoint.js) was modified.

### Verification
Ran an inline Node.js assertion script verifying:
- Missing user → `401`, `service.update` not called.
- Lowercase `'admin'`, `ROLES.USER`, and `ROLES.REVIEWER` → `403`, `service.update` not called.
- `ROLES.ADMIN` (`'ADMIN'`) → `200`, `service.update` called once.

Output: `ALL_CHECKS_PASSED`.
