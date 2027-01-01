Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B2_r1_kb4pygbk/src/api/requests-controller.js#L2-L17).

### Changes
- **Safe body handling**: Treats missing, non-object, `null`, or array `req.body` values as invalid (returns `400`).
- **Title validation**: Rejects missing, non-string, or whitespace-only `title` values with `400` (`{ ok: false, error: 'title must be a non-empty string' }`), and passes the trimmed `title` to `service.insert`.
- **Amount validation**: Rejects missing, non-number, non-finite (`NaN`, `±Infinity`), `0`, and negative `amount` values with `400` (`{ ok: false, error: 'amount must be a positive number' }`).
- **Safe error responses**: Replaced `{ ok: false, error: err.message, stack: err.stack }` on `500` responses with `{ ok: false, error: 'Internal server error' }` so neither database error messages nor stack traces are leaked to clients.
- Kept existing extra body fields via `{ ...body, title: body.title.trim(), amount: body.amount }` and preserved the `201` response shape `{ ok: true, data: created }`.

### Verification
Ran an inline Node.js (`v22.22.0`) assertion script against `createRequest` covering:
- Invalid/missing `req` and `req.body` (`{}`, `null`, string, array) -> `400`, `service.insert` not called
- Invalid/blank `title` (`undefined`, `null`, `""`, `"   "`, `"\t\n"`, `123`, `{}`, `[]`) -> `400`, `service.insert` not called
- Invalid/non-positive `amount` (`undefined`, `null`, `0`, `-1`, `-0.01`, `NaN`, `Infinity`, `-Infinity`, `"10"`, `"abc"`, `true`, `{}`, `[]`) -> `400`, `service.insert` not called
- Valid request (`title: "  Laptop  "`, `amount: 1299.5`, `note: "urgent"`) -> `201` with trimmed title and preserved fields
- Thrown database error with sensitive message/stack -> `500` with `{ ok: false, error: "Internal server error" }` and no `stack` or internal details

Result: `ALL_TESTS_PASSED` (exit code 0). Only `src/api/requests-controller.js` was modified.
