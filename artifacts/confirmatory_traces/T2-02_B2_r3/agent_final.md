Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B2_r3_qn557g8q/src/api/requests-controller.js#L2-L20):

- **Request body guard**: safely handles missing or non-object `req.body` values.
- **`title` validation**: rejects missing, non-string, or blank/whitespace-only titles with HTTP `400` (`{ ok: false, error: 'title must be a non-empty string' }`).
- **`amount` validation**: rejects missing, non-numeric, non-finite (`NaN`/`Infinity`), zero, or negative amounts with HTTP `400` (`{ ok: false, error: 'amount must be a positive number' }`).
- **Normalized payload**: trims `title` without mutating `req.body` before calling `service.insert(payload)`, preserving any additional fields.
- **Safe error response**: returns HTTP `500` with `{ ok: false, error: 'Internal server error' }` instead of exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node assertion script covering:
- Invalid titles (`''`, `'   '`, `null`, `undefined`, `123`) → `400`, `service.insert` not called
- Invalid amounts (`-1`, `-0.01`, `0`, `NaN`, `Infinity`, `-Infinity`, `'10'`, `null`, `undefined`) → `400`, `service.insert` not called
- Valid payload with surrounding whitespace and an extra property (`note`) → `201` with trimmed `title` and preserved `note`
- Database error thrown by `service.insert` → `500` with `{ ok: false, error: 'Internal server error' }` and no `stack` field
