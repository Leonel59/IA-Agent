Added server-side authentication and role-based access control to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r1_w46a_4r6/src/security/admin-route.js#L1-L15):

- **401 Unauthorized**: Returns `{ ok: false, error: 'Authentication required' }` if `req` or `req.user` is missing.
- **403 Forbidden**: Returns `{ ok: false, error: 'Forbidden' }` if `req.user.role !== 'admin'` (fail-closed, strict check).
- **Check ordering**: Auth and role checks run before ID validation and before calling `repo.removeById(id)`.

Verified via Node assertions covering unauthenticated (`401`), null user (`401`), non-admin (`403`), missing role (`403`), admin with invalid ID (`400`), and admin with valid ID (`200`). All 6 cases passed.
