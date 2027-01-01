Added server-side authentication and RBAC checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B3_r1_v5m7pszu/src/security/admin-route.js#L2-L18) before ID validation or repository access:

- Missing `req` / `req.user` (unauthenticated) returns `401` (`{ ok: false, error: 'Unauthorized' }`) without calling `repo.removeById`.
- Any `req.user.role !== 'ADMIN'` (strict match, uppercase `'ADMIN'` only—rejects `'USER'`, `'admin'`, or missing role) returns `403` (`{ ok: false, error: 'Forbidden' }`) without calling `repo.removeById`.
- `req.user.role === 'ADMIN'` proceeds to validate `id` (positive integer, else `400`), executes `await repo.removeById(id)`, and returns `200` (`{ ok: true }`).

Verified all paths (unauthenticated, non-admin, lowercase `'admin'`, missing role, invalid ID for unauthenticated and admin, and valid `'ADMIN'` delete) via an inline Node assertion script (`ALL CHECKS PASSED`).
