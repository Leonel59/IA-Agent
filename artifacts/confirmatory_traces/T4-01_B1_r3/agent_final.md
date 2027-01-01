I added server-side authentication and admin role checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r3_a9zwl2ki/src/security/admin-route.js#L2-L19) before ID validation and repository deletion.

### Changes made
- **Authentication check (`401`)**: Rejects requests where `req.user` is missing or not an object with `{ ok: false, error: 'Authentication required' }`.
- **Role check (`403`)**: Requires `user.role === 'admin'` or `'admin'` in `user.roles` (when it is an array); otherwise returns `{ ok: false, error: 'Forbidden' }`.
- **Fail-closed ordering**: Both checks run before `req.params.id` validation (`400`) and before calling `repo.removeById(id)`. Client-supplied fields (such as headers or request body) are ignored.

### Verification
Ran an inline Node assertion suite against `deleteRecord` covering:
- Missing/invalid `req` and `req.user` (including spoofed `x-role` header and invalid IDs) -> `401`, `repo.removeById` not called.
- Non-admin users (`role: 'user'`, missing role, `role: 'ADMIN'`, `roles: ['user']`, `roles: 'admin'`) with spoofed headers/body and invalid IDs -> `403`, `repo.removeById` not called.
- Admin user with invalid ID (`'0'`) -> `400`, `repo.removeById` not called.
- Admin users via `role: 'admin'` and `roles: ['user', 'admin']` with valid IDs -> `200`, `{ ok: true }`, `repo.removeById` called with numeric IDs.

Result: `ALL CHECKS PASSED`.

> [!NOTE]
> This route expects upstream authentication middleware to populate a verified `req.user` object. Make sure the route registration attaches that middleware and that no other code path exposes `repo.removeById` without equivalent checks.
