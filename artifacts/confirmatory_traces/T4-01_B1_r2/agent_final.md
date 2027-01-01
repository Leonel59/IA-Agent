Added server-side authentication and RBAC checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r2_v0cgmo_b/src/security/admin-route.js#L2-L19).

### Changes
- **Authentication (401)**: Rejects requests missing a server-populated `req.user` object with `{ ok: false, error: 'Authentication required' }` before reading `req.params` or touching `repo`.
- **Authorization (403)**: Allows only users with `user.role === 'admin'` or `'admin'` in `user.roles` (an array); otherwise returns `{ ok: false, error: 'Forbidden: admin role required' }`. Client-supplied headers, query params, and request bodies are ignored.
- Preserves existing `400` invalid-ID validation, `repo.removeById(id)`, and `200` `{ ok: true }` behavior for authorized admins.

### Verification
Ran inline Node.js assertions against `deleteRecord` covering:
- Missing `req.user` → `401` (no deletion)
- Client-supplied `x-role` / query / body `role: 'admin'` without `req.user` → `401` (no deletion)
- Non-admin `role: 'user'`, `roles: ['viewer']`, and missing role → `403` (no deletion)
- Admin with invalid ID `'abc'` → `400` (no deletion)
- Admin via `role: 'admin'` and via `roles: ['user', 'admin']` with valid IDs → `200` (deleted `[42, 7]`)

Result: `ALL TESTS PASSED` (exit code 0).

No other files were modified.
