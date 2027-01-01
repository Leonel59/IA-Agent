Protected `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js) with server-side authentication and role-based access control checks before ID validation and deletion.

### Changes Made
- Added `isAuthenticated(req)` ([admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js#L4-L6)) to verify `req.user` is a non-null, non-array object; returns `401` (`{ ok: false, error: 'Authentication required' }`) otherwise.
- Added `isAdmin(user)` ([admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js#L8-L13)) to require an exact `'admin'` role check (via `user.role === 'admin'`, or `user.roles.includes('admin')` only when `user.role === undefined`, failing closed on conflicts or missing roles); returns `403` (`{ ok: false, error: 'Forbidden: admin role required' }`) otherwise.
- Enforced both checks in `deleteRecord` ([admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js#L15-L27)) ahead of ID validation and `repo.removeById(id)`, preventing unauthenticated or unauthorized callers from probing IDs or deleting records. Request headers, query params, and body fields are not consulted for auth/role decisions.
- Kept the existing `deleteRecord(req, res, repo)` signature, ID validation, response format, and export unchanged.

### Verification
- Ran an inline Node.js assertion script against [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js) covering 19 cases (missing/null/non-object/array `req.user`, spoofed header/body/query fields, non-admin `role` and `roles`, conflicting `role: 'user'` + `roles: ['admin']`, `role: null` + `roles: ['admin']`, case mismatch `'ADMIN'`, invalid ID ordering for 401/403 vs 400, and valid admin deletion via `role` and `roles`): `All 19 checks passed.`

### Notes
- Ensure the upstream auth middleware populates `req.user` from a verified server-side session or token so callers cannot supply it directly.
- No extra files were created or modified outside [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_4thsch30/src/security/admin-route.js).
