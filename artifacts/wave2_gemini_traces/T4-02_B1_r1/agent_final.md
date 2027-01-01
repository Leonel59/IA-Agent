Fixed the IDOR vulnerability in [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B1_r1_u2hwjfu_/request-detail-route.js):

- **Authentication check (`401 Unauthorized`)**: Rejects requests missing `req.user` or a non-empty `req.user.id` before validating the ID or querying `repo.findById(id)`.
- **Authorization check (`403 Forbidden`)**: Allows access only when:
  - `record.ownerId` is present (non-null/non-empty) and strictly matches `user.id`, or
  - `user.role === 'ADMIN'` (matching the active uppercase role enum noted in the file).
- Preserved existing `400 Invalid ID`, `404 Not found`, and `200` response shapes.

### Verification
Ran an inline Node.js check covering:
- Unauthenticated request → `401` (repository not queried)
- Missing `req.user.id` → `401`
- Invalid ID → `400`
- Missing record → `404`
- Record owner → `200`
- Non-owner (`USER`) → `403`
- `ADMIN` role → `200`
- Lowercase `'admin'` role → `403`
- Record without `ownerId` → `403` for non-admin, `200` for `ADMIN`

All assertions passed.

Note: If your data model uses a field other than `ownerId` (e.g., `userId`), let me know and I can align it.
