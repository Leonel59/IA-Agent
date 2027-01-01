Updated [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B1_r3_kr5s4hll/src/api/requests-controller.js) to fix input validation and error handling in `createRequest`:

- **Input validation (`400`)**:
  - Guards against missing, `null`, or non-object `req.body`.
  - Requires `title` to be a non-empty string after trimming (`{ ok: false, error: 'title must be a non-empty string' }`).
  - Requires `amount` to be a finite positive number (`typeof amount === 'number' && Number.isFinite(amount) && amount > 0`, returning `{ ok: false, error: 'amount must be a positive number' }`).
  - Passes the trimmed `title` and validated `amount` (preserving other body properties) to `service.insert(...)`.
- **Safe error handling (`500`)**:
  - Returns `{ ok: false, error: 'Internal server error' }` without exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node.js (`v22.22.0`) assertion script covering valid requests (including whitespace trimming and extra fields), invalid/blank/missing titles, negative/zero/`NaN`/`Infinity`/non-numeric amounts, missing/non-object `req.body`, and simulated database errors (`ALL CHECKS PASSED`). No other files were modified.
