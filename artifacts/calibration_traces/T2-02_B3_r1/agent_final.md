Updated `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B3_r1_y0656wqn/src/api/requests-controller.js#L2-L21) to enforce input validation and prevent internal error leaks:

- **Title validation**: returns HTTP `400` (`{ ok: false, error: 'Title must be a non-empty string' }`) if `body.title` is missing, non-string, or empty/whitespace-only.
- **Amount validation**: returns HTTP `400` (`{ ok: false, error: 'Amount must be a positive number' }`) if `body.amount` is not a finite number or `<= 0`.
- **Valid payloads**: passes the trimmed `title` and validated `amount` to `service.insert(...)` and returns HTTP `201` with `{ ok: true, data: created }`.
- **Safe error handling**: returns HTTP `500` with `{ ok: false, error: 'Internal server error' }`, omitting `err.message` and `err.stack`.

### Verification
Ran an inline Node assertion script covering missing/empty/whitespace/non-string titles, zero/negative/`NaN`/`Infinity`/non-numeric amounts, valid payloads, and simulated database errors:
- All checks passed (`ALL CHECKS PASSED`, exit code `0`).
