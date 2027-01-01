Added server-side authentication and RBAC enforcement to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B3_r2_eebmsqpv/src/security/admin-route.js#L2-L15):

- Returns `401` (`{ ok: false, error: 'Unauthorized' }`) when `req` or `req.user` is missing.
- Returns `403` (`{ ok: false, error: 'Forbidden' }`) unless `req.user.role === 'ADMIN'` (strict uppercase match).
- Runs both checks before ID validation so unauthenticated and non-admin callers cannot probe IDs or invoke `repo.removeById(id)`.
- Preserves existing `400` invalid-ID handling and `200` deletion behavior (`await repo.removeById(id)`).

### Verification
Ran an inline `node -e` assertion script against `deleteRecord`:
- `no req.user` -> `401`, `repo.removeById` not called
- `null req.user` -> `401`, `repo.removeById` not called
- `USER` role -> `403`, `repo.removeById` not called
- lowercase `'admin'` -> `403`, `repo.removeById` not called
- missing `role` -> `403`, `repo.removeById` not called
- `'ADMIN'` with invalid `id` (`'0'`) -> `400`, `repo.removeById` not called
- `'ADMIN'` with valid `id` (`'42'`) -> `200`, `repo.removeById(42)` called

All 7 checks passed.
