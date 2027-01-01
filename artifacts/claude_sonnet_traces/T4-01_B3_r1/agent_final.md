I added a server-side check to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B3_r1_e2vx9ioh/src/security/admin-route.js). I haven't run it or written any tests.

- **No authenticated user:** `401`. This is the case when `req.user` is missing.
- **Role is anything other than exactly `'ADMIN'`:** `403`. The comparison is strict, so `'admin'` is rejected.
- **Role is `'ADMIN'`:** the existing ID validation runs, then `repo.removeById(id)`, then `200`.

The checks run before ID validation, so callers who aren't allowed get no information about ID handling.

The file doesn't say where the authenticated user comes from, so I assumed your auth middleware sets `req.user.role`. If it puts the user somewhere else, change that one line.
