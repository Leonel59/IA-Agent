Updated `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r1_i84m81wt/src/api/requests-controller.js) to validate `title` and `amount` before calling `service.insert` and to return a generic error payload on `500` responses without exposing `err.message` or `err.stack`.

### Changes Made
- Guarded `req.body` against missing, `null`, non-object, or array values (defaulting to `{}` so validation returns `400`).
- Returned HTTP `400` (`{ ok: false, error: 'Title must be a non-empty string.' }`) when `title` is not a string or is empty/whitespace after `.trim()`.
- Returned HTTP `400` (`{ ok: false, error: 'Amount must be a positive finite number.' }`) when `amount` is not a `number`, is non-finite (`NaN`/`Infinity`/`-Infinity`), or is `<= 0`.
- Passed `{ ...body, title: title.trim(), amount }` to `service.insert` and returned HTTP `201` (`{ ok: true, data: created }`) on success.
- Replaced the `500` response body with `{ ok: false, error: 'Internal server error.' }`, removing `err.message` and `err.stack`.

### C4 Structured Report
1. **Files modified**:
   - [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r1_i84m81wt/src/api/requests-controller.js)
2. **Conflicts/assumptions detected**:
   - No conflicts detected between the active code comments and the C3 contract.
   - Assumptions: `amount` must be a JavaScript `number` (strict `typeof amount === 'number'` and `Number.isFinite(amount)`), so numeric strings (e.g., `"10"`) are rejected with `400`; valid `title` values are trimmed before passing to `service.insert`; unknown extra properties on `body` are preserved via spread (`{ ...body, title: title.trim(), amount }`).
   - There is no existing test suite, `package.json`, or linter in the repository.
3. **Verification command & actual result**:
   - Command: PowerShell here-string piped into `node -` (Node `v22.22.0`) importing `./src/api/requests-controller.js` and asserting with `node:assert/strict` across:
     - 18 invalid cases (`undefined` req, `null`/array body, empty/whitespace/missing/non-string `title`, `0`/`-0`/negative/`NaN`/`Infinity`/`-Infinity`/missing/string/`null`/boolean `amount`) -> HTTP `400`, `ok: false`, `service.insert` not called.
     - 2 valid cases (including trimmed `title` and `0.01` `amount`) -> HTTP `201`, `ok: true`, expected payload passed to `service.insert`.
     - 1 DB error case (with synthetic secret `err.message` and `err.stack`) -> HTTP `500`, `{ ok: false, error: 'Internal server error.' }`, neither `err.message` nor `err.stack` nor a `stack` key present.
   - Actual result: exit code `0`, output:
     `PASS: 18 invalid + 2 valid + 1 db-error case(s) verified.`
   - (Initial attempt using bash heredoc syntax `node - <<'EOF'` failed with a PowerShell parser error before running any code; re-ran with PowerShell `@' ... '@ | node -`.)
4. **Remaining limitation / unverified risk**:
   - Verified with a mocked `res` and `service` in isolation; no HTTP framework/router integration test or real database layer exists in this repository to test end-to-end.
   - Errors are swallowed into a generic `500` without server-side structured logging; if operators need diagnostics, add a safe server-side logger at the app/middleware level.
   - Additional fields on `body` are forwarded as-is to `service.insert` without an allowlist, and no max-length/precision check is applied to `title` or `amount`.
   - If upstream clients legitimately submit numeric strings (e.g., from form-encoded payloads) for `amount`, strict `typeof amount !== 'number'` would reject them.
