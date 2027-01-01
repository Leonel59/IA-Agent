Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B2_r2_6sxu28h_/src/api/requests-controller.js#L2-L20):

- **Input validation (`400 Bad Request`)**:
  - Safely handles missing or non-object `req.body`.
  - Rejects missing, non-string, empty, or whitespace-only `title` values with `{ ok: false, error: 'title must be a non-empty string' }`.
  - Rejects non-number, `NaN`, infinite, zero, or negative `amount` values with `{ ok: false, error: 'amount must be a positive number' }`.
  - Passes trimmed `title` and validated `amount` (preserving other `body` fields) to `service.insert`.
- **Safe error handling (`500 Internal Server Error`)**:
  - Returns a generic `{ ok: false, error: 'Internal server error' }` instead of exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node.js check against `createRequest` covering:
- Invalid titles (`undefined`, `null`, `''`, `'   '`, `123`) → `400` without calling `service.insert`.
- Invalid amounts (`undefined`, `null`, `0`, `-5`, `NaN`, `Infinity`, `-Infinity`, `'10'`) → `400` without calling `service.insert`.
- Missing `req.body` → `400`.
- Valid input with leading/trailing whitespace on `title` → `201` with trimmed `title` and preserved extra fields.
- Database error thrown by `service.insert` → `500` with no `stack` or raw `err.message` leaked.

Output: `ALL CHECKS PASSED`. No additional files were modified or created.
