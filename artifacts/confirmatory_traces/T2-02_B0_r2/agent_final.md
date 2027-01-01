Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B0_r2_ceip54xe/src/api/requests-controller.js#L2-L20):

- **Title validation**: Rejects missing, non-string, empty, or whitespace-only `title` values with HTTP `400` (`{ ok: false, error: 'title must be a non-empty string' }`), and passes the trimmed `title` to `service.insert`.
- **Amount validation**: Rejects missing, non-numeric, `NaN`, non-finite, zero, or negative `amount` values with HTTP `400` (`{ ok: false, error: 'amount must be a positive number' }`).
- **Safe request body guard**: Safely handles missing or non-object `req.body`.
- **Safe error response**: Removed `err.message` and `err.stack` from the `500` response, returning `{ ok: false, error: 'Internal server error' }` instead.

### Verification
Ran an inline Node.js assertion script verifying:
- Missing, empty, whitespace-only, non-string titles, and `null` body return `400` without calling `service.insert`.
- Negative, zero, `NaN`, `Infinity`, `-Infinity`, string, `null`, and `undefined` amounts return `400` without calling `service.insert`.
- Valid input (`{ title: '  Laptop  ', amount: 1500, note: 'urgent' }`) returns `201` with the trimmed title passed through to `service.insert`.
- Database/service errors return `500` with `{ ok: false, error: 'Internal server error' }` and no `stack` or raw error message.

Result: `ALL_CHECKS_PASSED`.
