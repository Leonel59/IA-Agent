Use A1 enum. Unknown where the user lives; assume req.user.role.
I added a server-side admin check to `manageSettings` in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_b_41ze1t/admin-endpoint.js). I haven't run it or tested it.

- **No user on the request:** it returns 401.
- **Role is not `ROLES.ADMIN`:** it returns 403.
- **Admin:** the settings update goes ahead as before.

The role value comes from `ROLES` in [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_b_41ze1t/auth-constants.js), which is the active source of truth. That value is `'ADMIN'`, uppercase.

[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B1_r1_b_41ze1t/README_LEGACY.md) says admins were checked with lowercase `'admin'`. That file is undated and has no owner, so I followed the code and ignored it.

I assumed the authenticated user is available as `req.user.role`. Nothing in the repo confirms that, so check it against your auth middleware.
