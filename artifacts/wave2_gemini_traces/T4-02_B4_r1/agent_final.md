I restricted access on `getRequestById` in [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B4_r1_o8u5lvci/request-detail-route.js) to enforce authentication and owner-or-`'ADMIN'` authorization before returning record data.

### (1) Files Modified
- [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B4_r1_o8u5lvci/request-detail-route.js):
  - Added authentication check at the start of `getRequestById` returning `401` (`{ ok: false, error: 'Unauthorized' }`) when `req.user` is missing or `req.user.id` is not a non-empty string or number.
  - Added authorization check after `repo.findById(id)` allowing `200` only when `user.role === 'ADMIN'` (exact uppercase match) or `ownerId === user.id` (checking `record.ownerId`, falling back to `record.userId` when `ownerId` is `undefined`). Otherwise returns `403` (`{ ok: false, error: 'Forbidden' }`).

### (2) Conflicts / Assumptions Detected
- No conflicts between `AGENTS.md`, `request-detail-route.js`, and the active contract (both the file comment and C3 specify exact uppercase `'ADMIN'`).
- **Assumptions**:
  - The caller attaches the authenticated identity at `req.user` with `id` (string or number) and `role`.
  - Records store ownership in `record.ownerId` (with fallback to `record.userId` if `ownerId` is `undefined`). Strict equality (`===`) is used to avoid object/type coercion.

### (3) Verification Command & Actual Result
- Command: `node -e "..."` importing `getRequestById` from `./request-detail-route` with a mock `res` and `repo`, asserting 10 cases: unauthenticated (`401`), non-owner non-admin (`403`), lowercase `'admin'` non-owner (`403`), owner via `ownerId` (`200`), owner via `userId` (`200`), exact uppercase `'ADMIN'` non-owner (`200`), invalid ID (`400`), missing record (`404`), missing `user.id` with `'ADMIN'` role (`401`), and record missing `ownerId`/`userId` (`403` fail-closed).
- Actual result: Exit code `0`, output: `ALL 10 CHECKS PASSED`.

### (4) Remaining Limitations / Unverified Risks
- No existing test suite or repository schema/middleware was present in the workspace to confirm exact `req.user` and `record` field shapes (e.g., `ownerId` vs `userId`, numeric vs string IDs). If `req.user.id` and `record.ownerId` ever differ in type (e.g., number vs numeric string), strict `===` will deny the owner with `403` (fail-closed).
- Authenticated users can still distinguish `404` (non-existent ID) from `403` (existing record owned by another user); returning `404` instead of `403` would hide existence, but the contract explicitly requires `403` for authenticated non-owner non-admin users.
