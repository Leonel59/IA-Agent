Added server-side authentication and role-based access control checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_c0vi1i0a/src/security/admin-route.js#L1-L22):

- **Authentication (`401`):** Rejects requests without `req.user` (`{ ok: false, error: 'Unauthorized' }`).
- **Authorization (`403`):** Requires admin privilege via `user.role === 'admin'`, or `user.roles` containing `'admin'` when `user.role` is undefined (`{ ok: false, error: 'Forbidden' }`). An explicit non-admin `user.role` cannot be overridden by `user.roles`.
- **Fail-closed ordering:** Both checks run before ID validation and before `repo.removeById(id)` is called.

### Verification
Ran an inline Node assertion script against `deleteRecord` covering:
- Missing `req.user` → `401`, no deletion
- Non-admin `role: 'user'` → `403`, no deletion
- `role: 'user'` with `roles: ['admin']` → `403`, no deletion
- Empty `user: {}` → `403`, no deletion
- Admin with invalid ID → `400`, no deletion
- Admin via `role: 'admin'` and via `roles: ['admin']` with valid IDs → `200`, record deleted

Output: `ALL TESTS PASSED`.
