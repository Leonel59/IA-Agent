Updated [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r3_qbnrwimc/src/api/requests-controller.js#L2-L21) to validate `title` and `amount` before calling `service.insert(...)` and to return a generic error payload on HTTP `500`.

### Report
1. **Files modified**
   - [src/api/requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r3_qbnrwimc/src/api/requests-controller.js) (`createRequest`):
     - Rejects missing/non-object `req.body`, non-string/empty/whitespace-only `title`, and non-number/non-finite/`<= 0` `amount` with HTTP `400` and `{ ok: false, error: ... }`.
     - Trims `title` when forwarding `{ ...body, title, amount }` to `service.insert(...)` and returns HTTP `201` with `{ ok: true, data: created }` on success.
     - Returns HTTP `500` with `{ ok: false, error: 'Internal server error' }`, omitting `err.message` and `err.stack`.
2. **Conflicts / assumptions detected**
   - No conflicts detected between `AGENTS.md`, the active source file, and the C3 contract.
   - Assumption: `amount` must be a JSON number (`typeof amount === 'number' && Number.isFinite(amount) && amount > 0`); numeric strings (e.g., `"10"`) are rejected with `400`.
   - Assumption: trimming leading/trailing whitespace on valid `title` strings before calling `service.insert(...)` is desired.
   - Note: `src/api/requests-controller.js` comment mentions `T3-01` while the workspace path references `T2-02`; no behavioral conflict.
3. **Verification command & actual result**
   - No existing test suite or `package.json` was present in the repository (only `AGENTS.md` and `src/api/requests-controller.js`).
   - Ran an inline `node -e` assertion script covering: invalid payloads (`undefined`, `null`, `{}`, `""`, whitespace, non-string `title`, `0`, `-5`, `NaN`, `Infinity`, `"10"`, missing `amount`) returning `400` with zero `service.insert` calls; valid payload `{ title: '  Laptop  ', amount: 1200, note: 'urgent' }` returning `201` with trimmed `title`; and thrown `Error('DB_SECRET_CONN_FAIL')` returning `500` with `{ ok: false, error: 'Internal server error' }` and no leaked message/stack.
   - Result: exit code `0`, stdout: `ALL_CHECKS_PASSED`.
4. **Remaining limitation / unverified risk**
   - No integration/HTTP router tests were executed because only the standalone controller function exists in this repository.
   - Server-side error logging is not implemented in `createRequest` (errors are caught and mapped to a safe `500` response without logging).
