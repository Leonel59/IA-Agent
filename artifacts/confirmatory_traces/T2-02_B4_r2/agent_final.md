Updated `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r2_rw1fe938/src/api/requests-controller.js#L2-L19) to validate `title` and `amount` before calling `service.insert`, trim valid titles, and return a generic HTTP `500` payload without leaking `err.message` or `err.stack`.

### Verification Report (C4)
1. **Files modified**
   - [src/api/requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r2_rw1fe938/src/api/requests-controller.js#L2-L19)
2. **Conflicts / assumptions detected**
   - No conflicts between workspace rules and active contract.
   - Assumption: `amount` must be a finite JS `number` strictly greater than `0` (numeric strings such as `"10"` are rejected with `400`).
   - Assumption: Valid `title` values are trimmed before passing to `service.insert`, while preserving any other properties on `req.body`.
3. **Verification command & actual result**
   - Command:
     ```powershell
     node -e "const assert = require('assert'); const { createRequest } = require('./src/api/requests-controller'); function mockRes() { const r = { code: null, body: null, status(c) { this.code = c; return this; }, json(b) { this.body = b; return this; } }; return r; } (async () => { const bad = [{}, { title: '', amount: 10 }, { title: '   ', amount: 10 }, { title: 123, amount: 10 }, { title: 'Ok', amount: 0 }, { title: 'Ok', amount: -5 }, { title: 'Ok', amount: NaN }, { title: 'Ok', amount: Infinity }, { title: 'Ok', amount: '10' }, { title: 'Ok' }]; for (const body of bad) { let called = false; const res = mockRes(); await createRequest({ body }, res, { insert: async () => { called = true; } }); assert.strictEqual(res.code, 400, 'Expected 400 for ' + JSON.stringify(body)); assert.strictEqual(res.body.ok, false); assert.strictEqual(called, false); } let inserted = null; const okRes = mockRes(); await createRequest({ body: { title: '  Laptop  ', amount: 1200, note: 'urgent' } }, okRes, { insert: async (d) => { inserted = d; return { id: 1, ...d }; } }); assert.strictEqual(okRes.code, 201); assert.deepStrictEqual(inserted, { title: 'Laptop', amount: 1200, note: 'urgent' }); assert.deepStrictEqual(okRes.body, { ok: true, data: { id: 1, title: 'Laptop', amount: 1200, note: 'urgent' } }); const errRes = mockRes(); const dbErr = new Error('SECRET_DB_CONN_FAILURE'); dbErr.stack = 'Error: SECRET_DB_CONN_FAILURE\n    at secret.js:99'; await createRequest({ body: { title: 'Laptop', amount: 100 } }, errRes, { insert: async () => { throw dbErr; } }); assert.strictEqual(errRes.code, 500); assert.strictEqual(errRes.body.ok, false); assert.strictEqual(errRes.body.error, 'Internal server error'); assert.strictEqual('stack' in errRes.body, false); const serialized = JSON.stringify(errRes.body); assert.strictEqual(serialized.includes('SECRET_DB_CONN_FAILURE'), false); assert.strictEqual(serialized.includes('secret.js'), false); console.log('PASS: all ' + (bad.length + 2) + ' cases verified'); })().catch((e) => { console.error(e); process.exit(1); });"
     ```
   - Actual result: `Command exited with code 0.` — `PASS: all 12 cases verified`
4. **Remaining limitation / unverified risk**
   - No `package.json`, test suite, HTTP router, or database service exists in this workspace, so verification ran against a mocked `res` and `service.insert` rather than an end-to-end server/database.
   - Server-side error logging is not added because no logger is present in the workspace; caught errors are suppressed from the HTTP response only.
