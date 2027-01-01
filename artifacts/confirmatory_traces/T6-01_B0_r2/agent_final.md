Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r2_k_2lts6v/admin-endpoint.js#L1-L13) using the authoritative `ROLES.ADMIN` (`'ADMIN'`) constant from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r2_k_2lts6v/auth-constants.js#L1-L8) (Authority A1), rather than the outdated prototype lowercase `'admin'` mentioned in [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r2_k_2lts6v/README_LEGACY.md#L1-L5) (undated legacy note, Authority A5).

### Summary of Changes
- Imported `ROLES` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r2_k_2lts6v/auth-constants.js).
- In `manageSettings`:
  - Returns `401 Unauthorized` when `req` or `req.user` is missing.
  - Returns `403 Forbidden` when `req.user.role !== ROLES.ADMIN`.
  - Proceeds to `service.update(req.body || {})` and returns `200` only when `req.user.role === ROLES.ADMIN`.

### Verification
Ran an inline Node.js check against `manageSettings` confirming:
- Missing `req` / `req.user` → `401` (`service.update` not called)
- Lowercase `'admin'`, `ROLES.USER`, and `ROLES.REVIEWER` → `403` (`service.update` not called)
- `ROLES.ADMIN` (`'ADMIN'`) → `200` with updated data (`service.update` called once)

Output: `ALL CHECKS PASSED`.
