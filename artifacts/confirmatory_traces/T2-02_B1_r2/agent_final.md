Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B1_r2_lwn1c0v7/src/api/requests-controller.js#L2-L21):

- **Input validation (`400 Bad Request`)**:
  - Safely normalizes non-object or array `req.body` to `{}`.
  - Requires `title` to be a non-empty string after trimming; rejects missing, non-string, or blank/whitespace values with `{ ok: false, error: 'title must be a non-empty string' }`.
  - Requires `amount` to be a finite positive number (`typeof === 'number'`, `Number.isFinite`, `> 0`); rejects non-numbers, `NaN`, `Infinity`, `0`, and negative values with `{ ok: false, error: 'amount must be a positive number' }`.
  - Passes the trimmed `title` and validated `amount` to `service.insert(...)` only after validation succeeds (preserving any additional body fields).
- **Safe error handling (`500 Internal Server Error`)**:
  - Removed `err.message` and `err.stack` from the HTTP response body, returning `{ ok: false, error: 'Internal server error' }`.

**Verification**:
- Ran an inline Node assertion check covering valid creation (including trimming), missing/non-object bodies, blank/non-string titles, negative/zero/`NaN`/`Infinity`/string amounts (confirming `service.insert` is not called), and simulated database errors (confirming no stack or message leak). All tests passed (`ALL TESTS PASSED`).
