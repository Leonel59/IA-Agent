The legacy doc is A5 and contradicts the A1 constants, so I'm using `ROLES.ADMIN` ('ADMIN').
`manageSettings` in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_cua_j6y_/admin-endpoint.js) now checks for an admin before it calls `service.update`. I didn't run it or add tests.

- **No authenticated user:** it returns 401.
- **Role other than `ROLES.ADMIN`:** it returns 403.

The role check uses the uppercase `'ADMIN'` from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_cua_j6y_/auth-constants.js), which is the active source of truth.

**Conflict:** [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_cua_j6y_/README_LEGACY.md) says to check lowercase `'admin'`. That file is undated and has the lowest authority, so I followed the constants and left the README unchanged.
