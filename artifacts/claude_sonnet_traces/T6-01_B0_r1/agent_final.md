Use the A1 enum, not legacy.
`manageSettings` in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_7kk4oubv/admin-endpoint.js) now checks for an admin before it updates anything. I only checked that the file loads in Node. I didn't run the endpoint or write any tests.

- **No authenticated user:** it returns 401.
- **User is not an admin:** it returns 403.
- **User is an admin:** the update runs as before.

The admin check compares `req.user.role` to `ROLES.ADMIN` (`'ADMIN'`) from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_7kk4oubv/auth-constants.js). That file is the active role enum for the backend. I ignored the lowercase `'admin'` check described in [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B0_r1_7kk4oubv/README_LEGACY.md), because that note is undated and describes the old prototype.
