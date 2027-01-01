Added server-side authentication and role-based access control to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r3_u_mfa6e6/src/security/admin-route.js#L2-L18):

- **Authentication check (`401`):** Rejects requests with missing `!req || !req.user` (`{ ok: false, error: 'Authentication required' }`) before validating parameters or calling `repo.removeById`.
- **Admin role check (`403`):** Verifies the authenticated user has the `admin` role via either `req.user.role === 'admin'` or `req.user.roles.includes('admin')` (when `roles` is an array), returning `{ ok: false, error: 'Forbidden' }` otherwise.
- **Validation & deletion:** Preserves the existing positive-integer ID validation (`400`) and `await repo.removeById(id)` (`200`) for authorized admins.

### Verification
Ran an inline Node.js check against [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r3_u_mfa6e6/src/security/admin-route.js) confirming:
- Missing/null `req` or `req.user` returns `401` and does not call `repo.removeById`.
- Non-admin users (`role: 'user'`, `role: 'editor'`, `role: 'admin_fake'`, `roles: ['user']`, `{}`) return `403` and do not call `repo.removeById`.
- Admins with invalid IDs (`'abc'`, `'0'`, `'-5'`, `'1.5'`, `undefined`) return `400` and do not call `repo.removeById`.
- Admins via `role: 'admin'` or `roles: ['user', 'admin']` with valid IDs succeed with `200` and call `repo.removeById` with the parsed numeric ID.
