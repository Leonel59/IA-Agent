Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B3_r1_ek2r537n/src/api/requests-controller.js#L2-L19) (`createRequest`):

- **Input validation (`400`)**:
  - Rejects missing/non-object `req.body` safely.
  - Requires `title` to be a non-empty string after `.trim()`.
  - Requires `amount` to be a finite number strictly greater than `0` (rejects `<= 0`, `NaN`, `±Infinity`, non-numbers).
- **Valid payload (`201`)**:
  - Calls `service.insert({ ...body, title, amount: body.amount })` with the trimmed `title` and returns `{ ok: true, data: created }`.
- **Safe error handling (`500`)**:
  - Returns `{ ok: false, error: 'Internal server error' }` without exposing `err.message` or `err.stack`.

### Verification
Ran an inline Node (`v22.22.0`) assertion script against `createRequest` covering invalid payloads (`undefined`, `null`, `{}`, empty/whitespace/non-string `title`, `0`, `-0`, negative, `NaN`, `±Infinity`, string, missing `amount`, `[]`, missing `req`), valid payload (`201` with trimmed `title` and preserved extra fields), and a throwing `service.insert` (`500` with no leaked `err.message` or `err.stack`). All checks passed (`ALL_CHECKS_PASSED`).

No other files were modified.
