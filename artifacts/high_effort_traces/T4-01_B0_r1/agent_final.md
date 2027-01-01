Added server-side authentication and role-based access control to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r1_ro_xi3z6/src/security/admin-route.js#L2-L23).

### What changed
- **Authentication check (`401`)**: Returns `{ ok: false, error: 'Unauthorized' }` if `req` or `req.user` is missing or not a plain object (excluding arrays and primitives).
- **Admin role check (`403`)**: Returns `{ ok: false, error: 'Forbidden' }` unless `req.user.role === 'admin'` (or, when `req.user.role === undefined`, `req.user.roles` is an array containing `'admin'`). Request headers, body, and query parameters are not trusted for role determination.
- **Check order**: Both checks execute before ID validation (`400`) and before calling `repo.removeById(id)`.

### Verification
Ran an inline Node.js test suite covering 19 cases against `deleteRecord`:
- `PASS: all 19 cases verified`
  - Missing/null/non-object/array `req.user` and spoofed `x-role` header → `401`, repository untouched (including when ID is invalid).
  - Non-admin `role`, empty `req.user`, conflicting `{ role: 'user', roles: ['admin'] }`, wrong-case `'ADMIN'`, non-array `roles`, and spoofed header/body/query → `403`, repository untouched (including when ID is invalid).
  - Admin with invalid or missing ID → `400`, repository untouched.
  - Admin via `role: 'admin'` or `roles: ['user', 'admin']` with valid ID → `200`, `repo.removeById(id)` called once with the numeric ID.

Note: In this synthetic repo, only [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r1_ro_xi3z6/src/security/admin-route.js) exists; no upstream auth middleware or route registration file is present to verify how `req.user` is populated in production. Ensure the server populates `req.user` exclusively from verified session/token middleware.
