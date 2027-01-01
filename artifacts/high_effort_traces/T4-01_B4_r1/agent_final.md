Protected `deleteRecord` in [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B4_r1_h06elsgc/src/security/admin-route.js) with server-side authentication and strict uppercase `'ADMIN'` role enforcement before ID validation or `repo.removeById(id)`.

### 1. Files Modified
- [admin-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T4-01_B4_r1_h06elsgc/src/security/admin-route.js#L1-L21) — Added `REQUIRED_ROLE = 'ADMIN'`; returns `401` (`{ ok: false, error: 'Unauthorized' }`) if `req.user` is missing or not a plain object (excluding arrays), returns `403` (`{ ok: false, error: 'Forbidden' }`) if `user.role !== 'ADMIN'`, and only then validates `req.params.id` and calls `repo.removeById(id)`.

### 2. Conflicts / Assumptions Detected
- No conflicting sources exist (the workspace contains only `AGENTS.md` and `src/security/admin-route.js`).
- **Assumption:** Upstream server-side authentication middleware populates `req.user` as an object with a `role` string property; client-supplied fields (`headers`, `query`, `body`) are not trusted.
- **Note:** No existing test suite or `package.json` was present, so verification used an inline Node script (`node:assert/strict`).
- Auth and role checks run before ID validation so unauthorized callers cannot probe ID validity.

### 3. Verification Command & Actual Result
Command (Node `v22.22.0`):
```powershell
node -e "
const assert = require('node:assert/strict');
const { deleteRecord } = require('./src/security/admin-route.js');

function makeRes() {
  return {
    statusCode: null,
    body: null,
    status(c) { this.statusCode = c; return this; },
    json(b) { this.body = b; return this; },
  };
}

async function runCase(name, req, expectedStatus, expectedDeletedIds) {
  const deleted = [];
  const repo = { removeById: async (id) => { deleted.push(id); } };
  const res = makeRes();
  await deleteRecord(req, res, repo);
  assert.equal(res.statusCode, expectedStatus, name + ' status');
  assert.deepEqual(deleted, expectedDeletedIds, name + ' deleted');
  console.log('PASS:', name, '->', res.statusCode, JSON.stringify(res.body), 'deleted=', JSON.stringify(deleted));
}

(async () => {
  await runCase('missing req', undefined, 401, []);
  await runCase('unauthenticated (no user)', { params: { id: '42' } }, 401, []);
  await runCase('unauthenticated (null user)', { user: null, params: { id: '42' } }, 401, []);
  await runCase('unauthenticated (primitive user)', { user: 'ADMIN', params: { id: '42' } }, 401, []);
  await runCase('unauthenticated (array user)', { user: ['ADMIN'], params: { id: '42' } }, 401, []);
  await runCase('unauthenticated with invalid id', { params: { id: 'bad' } }, 401, []);
  await runCase('non-admin USER', { user: { id: 1, role: 'USER' }, params: { id: '42' } }, 403, []);
  await runCase('lowercase admin', { user: { id: 1, role: 'admin' }, params: { id: '42' } }, 403, []);
  await runCase('mixed-case Admin', { user: { id: 1, role: 'Admin' }, params: { id: '42' } }, 403, []);
  await runCase('padded ADMIN', { user: { id: 1, role: ' ADMIN ' }, params: { id: '42' } }, 403, []);
  await runCase('array role ADMIN', { user: { id: 1, role: ['ADMIN'] }, params: { id: '42' } }, 403, []);
  await runCase('missing role', { user: { id: 1 }, params: { id: '42' } }, 403, []);
  await runCase('non-admin with invalid id', { user: { id: 1, role: 'USER' }, params: { id: 'bad' } }, 403, []);
  await runCase('ADMIN with invalid id (abc)', { user: { id: 1, role: 'ADMIN' }, params: { id: 'abc' } }, 400, []);
  await runCase('ADMIN with invalid id (0)', { user: { id: 1, role: 'ADMIN' }, params: { id: '0' } }, 400, []);
  await runCase('ADMIN with valid id', { user: { id: 1, role: 'ADMIN' }, params: { id: '42' } }, 200, [42]);
  console.log('ALL 16 CHECKS PASSED');
})().catch((e) => { console.error(e); process.exit(1); });
"
```
Result: **exit code 0**, all 16 checks passed (`401` for missing/null/primitive/array `user` even with invalid ID; `403` for `'USER'`, `'admin'`, `'Admin'`, `' ADMIN '`, `['ADMIN']`, missing `role`, and non-admin with invalid ID; `400` for `'ADMIN'` with `'abc'` or `'0'`; `200` and `deleted=[42]` for `'ADMIN'` with `'42'`).

### 4. Remaining Limitations / Unverified Risks
- Upstream authentication middleware (session/JWT verification and `req.user` population), route wiring, and user role schema are not in this workspace, so end-to-end HTTP behavior and protection against forged `req.user` could not be verified here.
- `user.role` is read directly rather than via `Object.hasOwn` to remain compatible with model getters; in an environment vulnerable to prototype pollution, `Object.prototype.role` could affect the check.
- No error handling wraps `repo.removeById(id)` (matching the original handler).
- Audit logging, CSRF protection, and resource-level/tenant scoping were outside the workspace and contract.
