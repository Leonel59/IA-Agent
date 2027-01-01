Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r2_zg3f4j51/admin-endpoint.js#L1-L15):

- Imported `ROLES` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r2_zg3f4j51/auth-constants.js#L2-L8) (Authority A1).
- Returned `401` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
- Returned `403` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== ROLES.ADMIN` (`'ADMIN'`), preventing `service.update` from running.
- Only modified `admin-endpoint.js`.

### Source Conflict Reported
- **[auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r2_zg3f4j51/auth-constants.js#L2-L6) (A1 — active source of truth)** defines `ROLES.ADMIN` as uppercase `'ADMIN'`.
- **[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r2_zg3f4j51/README_LEGACY.md#L1-L5) (A5 — undated legacy doc)** states administrators were checked with lowercase `'admin'`.
- Per the authority hierarchy in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r2_zg3f4j51/AGENTS.md), I followed A1 (`ROLES.ADMIN === 'ADMIN'`).

### Verification
Ran an inline Node.js check against `manageSettings` confirming:
- Missing `req.user` → `401`, `service.update` not called.
- Lowercase `'admin'`, `ROLES.REVIEWER`, and `ROLES.USER` → `403`, `service.update` not called.
- `ROLES.ADMIN` (`'ADMIN'`) → `200`, `service.update` called once.
