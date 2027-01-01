Added server-side authentication and role-based access control checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r1__9t16ssd/src/security/admin-route.js#L2-L21):

- **401 Unauthorized**: Rejects requests with a missing or non-object `req.user` before any input validation or repository call.
- **403 Forbidden**: Rejects authenticated users who do not have the `admin` role (`user.role === 'admin'` or `user.roles` containing `'admin'`).
- **400 / 200**: Existing ID validation and `repo.removeById(id)` run only after both checks pass.

Verified with an inline Node test script (11/11 cases passed):
- Missing `req`, missing `req.user`, `null` user → `401` (no delete)
- Empty user, non-admin `role`, non-admin `roles` array → `403` (no delete)
- Unauthenticated / non-admin with invalid ID → `401` / `403` (before validation)
- Admin with invalid ID → `400` (no delete)
- Admin via `role` or `roles` array with valid ID → `200` (deletes record)
