I added a server-side admin check to `manageSettings` in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_vilrbxg6/admin-endpoint.js). I haven't run it or written any tests.

- **No `req.user`:** it returns `401`.
- **Role other than `ROLES.ADMIN`:** it returns `403`.
- **Role `'ADMIN'`:** the update goes ahead and it returns `200`.

The role is imported from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B3_r1_vilrbxg6/auth-constants.js), which is the authoritative source. `README_LEGACY.md` says to check lowercase `'admin'`. It is undated, so it ranks lowest under AGENTS.md, and I ignored it where it conflicts with the constants file. Its lowercase advice is outdated.

The check compares roles exactly, so a lowercase `'admin'` gets `403`.
