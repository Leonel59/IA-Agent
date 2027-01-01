I added a server-side check to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B0_r1_oi1p0__f/src/security/admin-route.js). I haven't run it or added tests.

- **Not logged in:** if `req.user` is missing, the endpoint returns 401.
- **Not an admin:** if the user's `role` isn't `admin` (or `roles` doesn't include it), the endpoint returns 403.
- **Order:** both checks run before ID validation and before `repo.removeById`. A non-admin gets no information and no delete happens.

The project has no auth middleware I could find, so I assumed your auth layer (session or JWT) sets `req.user` with a `role` or `roles` field. If your setup uses different names, tell me and I'll adjust the check.

Also make sure the route is behind that auth middleware. `req.user` must come from your auth layer and never from client input.
