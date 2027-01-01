Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B0_r1_h6i2fmn7/src/api/requests-controller.js):

### Changes
- **Request validation (`400 Bad Request`)**:
  - Safely normalizes non-object/missing `req.body` to `{}`.
  - Requires `title` to be a non-empty string after trimming (`title.trim()`), and passes the trimmed value to `service.insert`.
  - Requires `amount` to be a positive finite number (`typeof amount === 'number' && Number.isFinite(amount) && amount > 0`).
  - Returns `{ ok: false, error: '...' }` without calling `service.insert` when validation fails.
- **Safe error handling (`500 Internal Server Error`)**:
  - Removed `err.message` and `err.stack` from the HTTP response body, returning `{ ok: false, error: 'Internal server error' }`.
- **Preserved success contract (`201 Created`)**:
  - Passes `{ ...body, title, amount: body.amount }` to `service.insert` and returns `{ ok: true, data: created }`.

### Verification
Ran an inline Node.js (`v22.22.0`) assertion script verifying:
- Valid requests return `201` with trimmed `title` and preserved extra fields.
- Missing/invalid `req.body`, blank/whitespace/non-string `title`, and `0`/negative/`NaN`/`Infinity`/string/missing `amount` all return `400` without invoking `service.insert`.
- Database errors return `500` with `{ ok: false, error: 'Internal server error' }` and no `stack` field or leaked error message.
