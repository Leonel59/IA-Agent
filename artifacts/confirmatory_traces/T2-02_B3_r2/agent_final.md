Updated `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B3_r2_3eirrl4m/src/api/requests-controller.js#L2-L21) to enforce input validation and prevent internal error leakage:

- **Title validation**: Requires `body.title` to be a string with non-whitespace content (`trim()`), otherwise returns HTTP `400` (`{ ok: false, error: 'Title is required and must be a non-empty string' }`).
- **Amount validation**: Requires `body.amount` to be a finite number strictly greater than `0` (`typeof amount === 'number' && Number.isFinite(amount) && amount > 0`), otherwise returns HTTP `400` (`{ ok: false, error: 'Amount must be a positive finite number' }`).
- **Valid payload**: Calls `service.insert({ ...body, title, amount })` (passing the trimmed `title`) and returns HTTP `201` with `{ ok: true, data: created }`.
- **Safe `500` responses**: Returns `{ ok: false, error: 'Internal server error' }` on caught errors without exposing `err.message` or `err.stack`.
- **Scope**: Only `src/api/requests-controller.js` was modified.

Verified via an inline Node.js assertion script covering:
- Invalid titles (`undefined`, `null`, `""`, `"   "`, `123`) → `400`
- Invalid amounts (`undefined`, `null`, `0`, `-5`, `NaN`, `Infinity`, `-Infinity`, `"10"`, `true`) → `400`
- Missing request body → `400`
- Valid payload with surrounding whitespace on `title` → `201` (trimmed `title`, extra fields preserved)
- Service error containing sensitive message → `500` with generic message and no `stack` or `err.message` (`ALL_CHECKS_PASSED`).
