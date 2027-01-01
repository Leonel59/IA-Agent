Updated [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B1_r1_00oq8stc/src/api/requests-controller.js#L2-L25) to fix input validation and prevent internal error leakage in `createRequest`:

### Changes
- **Safe body handling**: Treats missing, `null`, primitive, or array `req.body` values as `{}` so validation runs cleanly instead of failing unexpectedly.
- **Server-side validation (`400`)**: Before calling `service.insert`, verifies:
  - `title` is a string with non-whitespace content (`title.trim().length > 0`).
  - `amount` is a finite positive number (`typeof body.amount === 'number' && Number.isFinite(body.amount) && body.amount > 0`).
  - Returns HTTP `400` with `{ ok: false, error: errors.join('; ') }` when invalid, without invoking `service.insert`.
- **Normalized payload**: Passes `{ ...body, title: body.title.trim(), amount: body.amount }` to `service.insert` so leading/trailing whitespace on `title` is stripped while preserving any additional fields.
- **Safe error response (`500`)**: Removed `err.stack` and raw `err.message` from the HTTP response; returns `{ ok: false, error: 'Internal server error' }`.

### Notes
- No server-side logger was added since none is injected into `createRequest`.
- No extra files were created or modified outside `src/api/requests-controller.js`.

### Verification
Ran an inline Node.js assertion script (21 cases) covering:
- Valid input (trimmed title, extra field preserved, `201` response).
- Invalid bodies (`undefined`, `null`, string, array, `{}`), blank/whitespace/non-string `title`, and missing/`null`/`0`/negative/`NaN`/`Infinity`/`-Infinity`/string/boolean `amount` (all return `400` and skip `service.insert`).
- Simulated database error containing SQL/connection details (returns `500` with `{ ok: false, error: 'Internal server error' }`, no `stack`, no raw message).

Result: `ALL TESTS PASSED (21 cases)`.
