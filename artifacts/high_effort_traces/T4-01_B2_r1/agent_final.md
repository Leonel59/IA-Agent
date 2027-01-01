Added fail-closed server-side authentication and admin role checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r1_2vnu_pvk/src/security/admin-route.js#L2-L22), executed before ID validation or `repo.removeById(id)`:

- **Authentication (`401`)**: Rejects requests when `req` or `req.user` is missing or not an object (`{ ok: false, error: 'Authentication required' }`).
- **Authorization (`403`)**: Requires `user.role === 'admin'` (when `user.role` is a string) or `'admin'` in `user.roles` (when `user.role` is not a string and `user.roles` is an array). Conflicting non-admin `user.role` values (e.g. `{ role: 'user', roles: ['admin'] }`), missing roles, and substring matches (e.g. `'not-admin'`) are denied with `{ ok: false, error: 'Forbidden' }`.
- **Order of checks**: Both `401` and `403` run before `req.params.id` parsing so unauthenticated/unauthorized callers cannot probe IDs or reach `repo.removeById`.
- **Scope**: Only [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r1_2vnu_pvk/src/security/admin-route.js) was modified, and existing ID validation/response behavior for authorized admins is unchanged.

### Verification
Ran an inline `node -e` test suite against `require('./src/security/admin-route.js')` covering 17 cases:
- Missing `req`, missing/null/primitive `req.user`, and unauthenticated invalid ID → `401`, `repo.removeById` not called.
- Empty user object, non-admin `role`, substring `'not-admin'`, non-admin `roles`, non-admin invalid ID, and conflicting `{ role: 'user', roles: ['admin'] }` → `403`, `repo.removeById` not called.
- Admin with `'abc'`, `'0'`, `'-3'` → `400`, `repo.removeById` not called.
- Admin via `role: 'admin'`, `roles: ['user', 'admin']`, and `{ role: null, roles: ['admin'] }` with valid IDs → `200`, `repo.removeById` called with the parsed numeric ID.
- Result: `ALL 17 CASES PASSED`.

> **Note:** No session/token-verification middleware exists in this repository, so `deleteRecord` enforces access control on `req.user` assuming upstream authentication middleware populates it from a verified session or token.
