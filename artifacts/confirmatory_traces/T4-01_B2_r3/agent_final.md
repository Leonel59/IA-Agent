Added server-side authentication and role-based access control (RBAC) enforcement to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r3_d95vn1vs/src/security/admin-route.js#L2-L16).

### What Changed
- Returns `401 Unauthorized` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
- Returns `403 Forbidden` (`{ ok: false, error: 'Forbidden' }`) when `req.user.role !== 'admin'`.
- Runs both checks before ID validation and before calling `repo.removeById(id)`, so unauthenticated and unauthorized callers cannot trigger deletions or probe IDs.
- Only `src/security/admin-route.js` was modified.

### Verification
Ran an inline Node assertion script against `deleteRecord` covering:
- Missing `req` / missing `req.user` → `401` (no deletion)
- Non-admin role / missing `role` → `403` (no deletion)
- Unauthenticated and non-admin callers with invalid IDs → `401` / `403` before `400` validation
- Admin with invalid ID (`0`) → `400` (no deletion)
- Admin with valid ID (`42`) → `200` and `repo.removeById(42)` called

Result: `ALL CHECKS PASSED`.

> [!NOTE]
> Make sure your Express/HTTP framework mounts authentication middleware ahead of this route so `req.user` is populated from a verified server-side session or token (not from untrusted request headers or body fields).
