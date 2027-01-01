Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B0_r1_3xkkkfka/src/api/requests-controller.js#L1-L47):

- **Added request validation (`validateRequest`)** before calling `service.insert(...)`:
  - Rejects missing, `null`, primitive, or array request bodies with HTTP `400`.
  - Requires `title` to be a non-empty string after trimming whitespace, and forwards the trimmed `title`.
  - Requires `amount` to be a finite positive number (`typeof === 'number'`, `Number.isFinite`, `> 0`), rejecting `0`, negative numbers, `NaN`, `Infinity`, strings, booleans, and `null`.
  - Returns `{ ok: false, error: '...' }` on `400` with all validation failures joined when both fields are invalid, without invoking `service.insert`.
- **Sanitized error responses**:
  - Replaced `{ ok: false, error: err.message, stack: err.stack }` with `{ ok: false, error: 'Internal server error' }` on HTTP `500` so stack traces and internal database error messages are never exposed to clients.
- **Preserved behavior**:
  - Valid requests still return HTTP `201` with `{ ok: true, data: created }` and preserve any extra properties on `req.body`.
  - Kept the existing `module.exports = { createRequest }` contract.

Verified via an inline Node.js assertion script covering all 25 cases (valid trimmed input, 22 invalid body/`title`/`amount` cases including combined errors, DB `Error` leak check, and non-`Error` throw): all 25 passed.
