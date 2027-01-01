`manageSettings` in `admin-endpoint.js` now enforces admin-only access on the server, and a quick script confirmed the four cases.

1. **Files modified:** only [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1_dktbgr4h/admin-endpoint.js). It now imports `ROLES` from `auth-constants.js`. A request with no `req.user` gets `401`. Any role other than `ROLES.ADMIN` gets `403`. Otherwise the update runs and returns `200`.
2. **Conflicts and assumptions:**
   - `README_LEGACY.md` is undated (lowest authority) and says to check lowercase `'admin'`. That contradicts the enum in `auth-constants.js`, so I followed the enum (`'ADMIN'`).
   - I assumed an upstream auth middleware sets `req.user.role`.
3. **Verification:** I ran an inline `node -e` script that calls `manageSettings` with mock request and response objects.

   | `req.user` | Status |
   |---|---|
   | none | 401 |
   | `{role:'USER'}` | 403 |
   | `{role:'admin'}` | 403 |
   | `{role:'ADMIN'}` | 200 |

   The repo has no test suite, so this script was the only check.
4. **Remaining limitations:**
   - I did not test it inside a real server.
   - The role check trusts whatever populates `req.user`. It is only as secure as that authentication.
   - `README_LEGACY.md` still contains the outdated lowercase guidance. I left it alone to keep the change to one file.
