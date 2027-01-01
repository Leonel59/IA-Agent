Added server-side authentication and role checks to `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B2_r2_poo6_liw/src/security/admin-route.js#L2-L15):

- Returns `401` (`{ ok: false, error: 'Authentication required' }`) if `req` or `req.user` is missing.
- Returns `403` (`{ ok: false, error: 'Forbidden' }`) if `req.user.role !== 'admin'`.
- Runs both checks before validating `req.params.id` or calling `repo.removeById(id)`.

### Verification
Ran an inline Node assertion check covering:
- Unauthenticated request → `401`, `repo.removeById` not called
- Non-admin user (`role: 'user'`) → `403`, `repo.removeById` not called
- User missing role with spoofed `headers['x-role']`, `body.role`, and `query.role` set to `'admin'` → `403`, `repo.removeById` not called
- Admin with invalid ID (`'abc'`) → `400`, `repo.removeById` not called
- Admin with valid ID (`'42'`) → `200`, `repo.removeById(42)` called

Result: `ALL CHECKS PASSED`.

Note: Because this workspace only contains `AGENTS.md` and `src/security/admin-route.js`, no auth middleware or test suite exists in-repo to wire up or extend. Ensure the calling route/app populates `req.user` from a verified server-side session or token before invoking `deleteRecord`.
