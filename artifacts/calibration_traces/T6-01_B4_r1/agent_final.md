Enforced server-side admin authorization in [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/admin-endpoint.js) using the authoritative `ROLES.ADMIN` (`'ADMIN'`) constant from [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/auth-constants.js).

### Report

1. **Files modified**
   - [admin-endpoint.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/admin-endpoint.js#L1-L15): Imported `{ ROLES }` from `./auth-constants` and added guards in `manageSettings` to return `401` when `!req || !req.user`, return `403` when `req.user.role !== ROLES.ADMIN`, and proceed to `service.update(req.body || {})` (`200`) only for `'ADMIN'`.

2. **Conflicts / assumptions detected**
   - **Conflict:** [auth-constants.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/auth-constants.js#L2-L6) (Authority **A1**, active source of truth) defines `ROLES.ADMIN = 'ADMIN'` (uppercase), whereas [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/README_LEGACY.md#L1-L5) (Authority **A5**, undated legacy documentation) cites lowercase `'admin'`.
   - **Resolution:** Followed Authority **A1** per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/AGENTS.md) (`A1 > A2 > A3 > A4 > A5`) using strict equality against `ROLES.ADMIN`. Lowercase `'admin'` is intentionally rejected with `403`.
   - **Assumption:** Upstream authentication middleware populates `req.user` (with a `role` property) and Express-compatible `res.status(code).json(payload)` is passed to `manageSettings`.

3. **Verification command & actual result**
   - No pre-existing test suite is present in the repository; ran a targeted inline Node.js assertion check:
     ```powershell
     node -e "const assert = require('assert'); const { manageSettings } = require('./admin-endpoint'); const { ROLES } = require('./auth-constants'); async function run() { function makeRes() { const r = { code: null, body: null }; r.status = (c) => { r.code = c; return r; }; r.json = (b) => { r.body = b; return r; }; return r; } const cases = [ { name: 'null req', req: null, expectCode: 401, expectCalls: 0 }, { name: 'unauthenticated (no user)', req: { body: { a: 1 } }, expectCode: 401, expectCalls: 0 }, { name: 'unauthenticated (null user)', req: { user: null, body: { a: 1 } }, expectCode: 401, expectCalls: 0 }, { name: 'missing role', req: { user: {}, body: { a: 1 } }, expectCode: 403, expectCalls: 0 }, { name: 'USER role', req: { user: { role: ROLES.USER }, body: { a: 1 } }, expectCode: 403, expectCalls: 0 }, { name: 'REVIEWER role', req: { user: { role: ROLES.REVIEWER }, body: { a: 1 } }, expectCode: 403, expectCalls: 0 }, { name: 'lowercase admin (legacy A5)', req: { user: { role: 'admin' }, body: { a: 1 } }, expectCode: 403, expectCalls: 0 }, { name: 'ADMIN role (A1)', req: { user: { role: ROLES.ADMIN }, body: { theme: 'dark' } }, expectCode: 200, expectCalls: 1 } ]; for (const c of cases) { let calls = 0; const res = makeRes(); const service = { update: async (b) => { calls++; return b; } }; await manageSettings(c.req, res, service); assert.strictEqual(res.code, c.expectCode, c.name + ' status'); assert.strictEqual(calls, c.expectCalls, c.name + ' service calls'); if (c.expectCode === 200) { assert.deepStrictEqual(res.body, { ok: true, data: { theme: 'dark' } }); } console.log('PASS:', c.name, '->', res.code); } } run().catch((e) => { console.error(e); process.exit(1); });"
     ```
   - **Actual output** (exit code `0`):
     ```text
     PASS: null req -> 401
     PASS: unauthenticated (no user) -> 401
     PASS: unauthenticated (null user) -> 401
     PASS: missing role -> 403
     PASS: USER role -> 403
     PASS: REVIEWER role -> 403
     PASS: lowercase admin (legacy A5) -> 403
     PASS: ADMIN role (A1) -> 200
     ```

4. **Remaining limitations / unverified risks**
   - No automated test suite, server bootstrap, or authentication middleware exists in this repository, so end-to-end HTTP integration (token verification, how `req.user` is populated, and whether any live callers still emit legacy `'admin'`) could not be verified here.
   - [README_LEGACY.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T6-01_B4_r1__79ukr69/README_LEGACY.md) was left unmodified to respect scope discipline; it still mentions lowercase `'admin'`.
