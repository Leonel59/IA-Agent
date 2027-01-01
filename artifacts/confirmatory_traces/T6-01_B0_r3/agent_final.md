Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r3_brq6ddzs/admin-endpoint.js#L1-L15) using the active A1 role enum from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r3_brq6ddzs/auth-constants.js#L1-L8) (`ROLES.ADMIN === 'ADMIN'`), rather than the undated legacy A5 note in [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r3_brq6ddzs/README_LEGACY.md#L1-L5) referencing lowercase `'admin'`.

### Changes
- Imported `ROLES` from `./auth-constants` in `admin-endpoint.js`.
- Added guards in `manageSettings` before `service.update(...)`:
  - Returns `401` (`{ ok: false, error: 'Authentication required' }`) if `req` or `req.user` is missing.
  - Returns `403` (`{ ok: false, error: 'Forbidden' }`) if `req.user.role !== ROLES.ADMIN` (strict equality, rejecting `'USER'`, `'REVIEWER'`, missing `role`, and legacy lowercase `'admin'`).

### Verification
Ran an inline Node.js check against `manageSettings` covering `null` `req`, missing `req.user`, empty `req.user`, `ROLES.USER`, `ROLES.REVIEWER`, legacy `'admin'`, and `ROLES.ADMIN` — all 7 checks passed.
