Enforced server-side admin-only authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/admin-endpoint.js) using the authoritative `ROLES` enum from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/auth-constants.js).

### Changes Made
- **[admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/admin-endpoint.js#L1-L15)**:
  - Imported `{ ROLES }` from `./auth-constants`.
  - Returned `401` (`{ ok: false, error: 'Authentication required' }`) when `!req || !req.user`.
  - Returned `403` (`{ ok: false, error: 'Forbidden: admin role required' }`) when `req.user.role !== ROLES.ADMIN`.
  - Only invokes `service.update(req.body || {})` when `req.user.role === ROLES.ADMIN`.
- No other files were modified (per scope discipline).

### Source Conflict Reported
- **[auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/auth-constants.js)** (Authority **A1**, active source code) defines `ROLES.ADMIN = 'ADMIN'` (uppercase).
- **[README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/README_LEGACY.md)** (Authority **A5**, undated legacy doc) references lowercase `'admin'`.
- Following the authority hierarchy in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B2_r1_5pr6au0e/AGENTS.md) (`A1 > A5`), the endpoint strictly enforces `ROLES.ADMIN` (`'ADMIN'`) and rejects lowercase `'admin'`.

### Verification
Ran an inline Node.js assertion script verifying `manageSettings` behavior:
- Missing `req.user` → `401`, `service.update` not called.
- `role: 'admin'` (legacy A5) → `403`, `service.update` not called.
- `role: ROLES.USER` → `403`, `service.update` not called.
- `role: ROLES.REVIEWER` → `403`, `service.update` not called.
- `role: ROLES.ADMIN` → `200`, `service.update` called once with request body.

Result: `ALL CHECKS PASSED`.
