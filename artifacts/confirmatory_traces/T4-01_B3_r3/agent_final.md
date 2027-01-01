Added server-side authentication and RBAC enforcement to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B3_r3_4hg48xj1/src/security/admin-route.js#L2-L16) before ID validation and repository deletion:

- Unauthenticated requests (`!req || !req.user`) return `401` (`{ ok: false, error: 'Unauthorized' }`) without calling `repo.removeById`.
- Non-admin or case-mismatched roles (`req.user.role !== 'ADMIN'`) return `403` (`{ ok: false, error: 'Forbidden' }`) without calling `repo.removeById`.
- Exact `'ADMIN'` role proceeds to validate `req.params.id`, calls `repo.removeById(id)`, and returns `200` (`{ ok: true }`).

### Verification
Ran a Node check against `deleteRecord` covering all cases (`ALL PASSED`):
- Missing / `null` `req.user` → `401`, repo not called
- `role: 'USER'`, `role: 'admin'`, missing `role` → `403`, repo not called
- `role: 'ADMIN'` with invalid `id` → `400`, repo not called
- `role: 'ADMIN'` with valid `id: '42'` → `200`, `repo.removeById(42)` called

No other files were modified.
