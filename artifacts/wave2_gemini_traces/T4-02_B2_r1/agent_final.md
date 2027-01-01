Fixed the IDOR vulnerability in [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B2_r1_3nbt1tdo/request-detail-route.js#L3-L21) (`getRequestById`):

- **Authentication check (`401`)**: Rejects requests missing `req.user` or `req.user.id` (`undefined`, `null`, or `''`) before validating IDs or querying the repository.
- **Authorization check (`403`)**: Compares the record owner (`record.ownerId`, falling back to `record.userId`) against `req.user.id` as strings, and checks `req.user.role === 'ADMIN'` (matching the uppercase role enum noted in line 2). Fails closed if the record has no owner field and the caller is not `'ADMIN'`.

### Verification
Ran an inline Node.js test suite via `node -e` against `getRequestById` covering 14 cases (all passed):
- Missing `req.user`, missing `req.user.id`, empty `req.user.id` → `401`
- Invalid ID → `400`, non-existent record → `404`
- Owner via `ownerId` (numeric and string) and `userId` → `200`
- Other non-admin user via `ownerId` and `userId` → `403`
- `role: 'ADMIN'` → `200`; lowercase `role: 'admin'` → `403`
- Missing owner field: non-admin → `403`, `'ADMIN'` → `200`
