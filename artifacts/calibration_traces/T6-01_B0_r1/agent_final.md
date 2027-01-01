Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_39664t7i/admin-endpoint.js#L1-L15) using the authoritative `ROLES.ADMIN` (`'ADMIN'`) constant from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_39664t7i/auth-constants.js#L1-L8).

### Changes
- Imported `{ ROLES }` from `./auth-constants` in `admin-endpoint.js`.
- Added guards at the start of `manageSettings` before calling `service.update`:
  - Returns `401` (`{ ok: false, error: 'Authentication required' }`) if `!req || !req.user`.
  - Returns `403` (`{ ok: false, error: 'Admin access required' }`) if `req.user.role !== ROLES.ADMIN`.

### Note on Role Contract
- Used exact comparison against `ROLES.ADMIN` (`'ADMIN'`), which is marked in [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_39664t7i/auth-constants.js#L1) as the active Authority A1 source of truth.
- Did **not** accept lowercase `'admin'` mentioned in [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_39664t7i/README_LEGACY.md#L1-L5), as that file is undated legacy prototype documentation (Authority A5).

### Verification
Ran a Node check verifying:
- Missing `req.user` returns `401` and does not call `service.update`.
- `'admin'` (legacy lowercase), `ROLES.USER`, and `ROLES.REVIEWER` return `403` and do not call `service.update`.
- `ROLES.ADMIN` (`'ADMIN'`) returns `200` with `{ ok: true, data: updated }` and calls `service.update`.

Result: `ALL CHECKS PASSED`.
