Added server-side authentication and role checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B3_r1_xrba0zxw/src/security/admin-route.js#L2-L15) before ID validation and deletion:

- **Unauthenticated** (`!req || !req.user || typeof req.user !== 'object'`): returns `401` (`{ ok: false, error: 'Unauthorized' }`) without calling `repo.removeById`.
- **Non-admin** (`req.user.role !== 'ADMIN'`): strictly checks the uppercase `'ADMIN'` role enum on `req.user` (ignoring client-supplied headers/body/query) and returns `403` (`{ ok: false, error: 'Forbidden' }`) without calling `repo.removeById`.
- **Authorized `'ADMIN'`**: preserves positive-integer `id` validation (`400` on invalid ID), executes `await repo.removeById(id)`, and returns `200` (`{ ok: true }`).

**Scope:** Only `src/security/admin-route.js` was modified. No other source files or tests exist in the workspace.

**Verification:** Ran an inline `node -e` assertion script covering 19 cases (missing/null/non-object `req.user`, spoofed role headers/body/query, missing/`'USER'`/`'admin'`/`'Admin'`/`' ADMIN '` / `['ADMIN']` roles, auth/role precedence over invalid ID, invalid IDs as `'ADMIN'`, and valid string/numeric IDs as `'ADMIN'`). Result: `PASS: 19/19 cases`.
