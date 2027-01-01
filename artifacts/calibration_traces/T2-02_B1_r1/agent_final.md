Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B1_r1__zj9u_xi/src/api/requests-controller.js):

- **Body & `title` validation**: Guards against missing/non-object `req.body` and rejects non-string or blank/whitespace-only `title` values with HTTP `400` (`{ ok: false, error: 'title must be a non-empty string' }`). Trims `title` before calling `service.insert`.
- **`amount` validation**: Rejects non-numeric, non-finite (`NaN`, `Infinity`), zero, or negative `amount` values with HTTP `400` (`{ ok: false, error: 'amount must be a positive number' }`).
- **Safe error response**: Returns HTTP `500` with `{ ok: false, error: 'Internal server error' }` instead of exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node.js assertion script against `createRequest` covering invalid/blank titles, invalid/non-positive/non-finite amounts, missing or non-object bodies, a valid request (verifying trimmed `title` and preserved extra fields), and a simulated database error (confirming no `stack` or raw error message is returned). All checks passed (`ALL CHECKS PASSED`).
