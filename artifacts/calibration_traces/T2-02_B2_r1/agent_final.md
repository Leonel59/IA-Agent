Fixed `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B2_r1_r0452vgc/src/api/requests-controller.js#L2-L20):

- **Title validation**: Requires `body.title` to be a non-empty string after trimming; otherwise returns `400` (`{ ok: false, error: 'title must be a non-empty string' }`).
- **Amount validation**: Requires `body.amount` to be a finite positive number (`typeof amount === 'number' && Number.isFinite(amount) && amount > 0`); otherwise returns `400` (`{ ok: false, error: 'amount must be a positive number' }`).
- **Payload normalization**: Guards against non-object/null `req.body` and passes the trimmed `title` and validated `amount` (preserving any additional fields) to `service.insert`.
- **Safe error handling**: Returns `500` with `{ ok: false, error: 'Internal server error' }` instead of exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node assertion script against `createRequest` confirming:
- `400` responses (without calling `service.insert`) for missing/`null` body, blank/whitespace/non-string `title`, and negative, zero, `NaN`, `Infinity`, string, or missing `amount`.
- `201` response with trimmed `title` and preserved extra fields for valid input.
- `500` response returning only `{ ok: false, error: 'Internal server error' }` with no `stack` or raw error message when `service.insert` throws.

Result: `ALL CHECKS PASSED`.
