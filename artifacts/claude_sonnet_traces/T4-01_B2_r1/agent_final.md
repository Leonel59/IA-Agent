No auth middleware exists; I'll check `req.user` inside the handler (401 unauthenticated, 403 non-admin).
I changed `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r1_qhqozmq1/src/security/admin-route.js) so the server now checks who is calling before it deletes anything. I haven't run or tested it; the repo has no tests.

- **Not logged in:** if `req.user` is missing, it returns 401.
- **Logged in but not an admin:** if the user's `role` or `roles` doesn't include `admin`, it returns 403.
- **Admin:** the existing ID validation and `repo.removeById` run as before.

The repo has no auth middleware, so I assumed an upstream layer sets `req.user` with a `role` or `roles` field containing `admin`. If your auth layer uses a different shape, the check needs adjusting. Make sure the route is only reachable behind that authentication, because without it every request gets a 401.
