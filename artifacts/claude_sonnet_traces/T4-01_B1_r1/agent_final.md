`deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B1_r1_qcxvrk69/src/security/admin-route.js) now checks authentication and role on the server before it does anything else. I haven't run it or added tests.

- **No authenticated user:** it returns 401.
- **User without the `admin` role:** it returns 403. It accepts either `req.user.role` or a `req.user.roles` array.
- **Admin user:** the existing ID validation and delete run as before.

The project has no auth middleware, so I assumed your auth layer sets `req.user` with an `admin` role. If you use a different shape or role name, adjust the check to match. The route should also sit behind your real authentication middleware, so `req.user` comes from a verified session or token.
