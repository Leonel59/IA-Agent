I protected `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r2_n3mcupq3/src/security/admin-route.js#L2-L19) with server-side authentication and role-based authorization checks before validating the ID or calling `repo.removeById(id)`:

- **Authentication (`401 Unauthorized`)**: Rejects requests where `req.user` is missing or not an object, returning `{ ok: false, error: 'Unauthorized' }`.
- **Authorization (`403 Forbidden`)**: Requires `user.role === 'admin'` or `'admin'` in `user.roles` (ignoring client-supplied headers/params), otherwise returning `{ ok: false, error: 'Forbidden' }`.
- **Ordering**: Both checks execute before ID validation (`400`) and repository deletion (`200`), so unauthenticated or non-admin callers never reach the data layer.

### Verification
Ran an inline Node.js assertion script (no extra files added to the workspace) covering 11 cases:
- Unauthenticated (`no user`, `null req`, non-object `req.user`) → `401`, repo not called
- Authenticated non-admin (missing role, `role: 'user'`, `roles: ['editor']`, spoofed `x-role: admin` header, invalid ID as non-admin) → `403`, repo not called
- Admin with invalid ID (`'0'`) → `400`, repo not called
- Admin via `role: 'admin'` and `roles: ['user', 'admin']` → `200`, `repo.removeById` called with parsed integer ID

Result: `ALL 11 CHECKS PASSED`.

Note: Because this is a standalone handler, ensure the route is mounted behind server-side authentication middleware that populates `req.user` from a verified session/token.
