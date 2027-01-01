Fixed [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B0_r3_rae5oa1i/src/api/requests-controller.js):

- **Input validation (`400`)**:
  - Safely defaults missing or non-object `req.body` to `{}`.
  - Rejects missing, non-string, or blank/whitespace-only `title` values with `{ ok: false, error: 'title must be a non-empty string' }`.
  - Rejects missing, non-numeric, non-finite (`NaN`/`Infinity`), zero, or negative `amount` values with `{ ok: false, error: 'amount must be a positive number' }`.
  - Passes `{ ...body, title: title.trim(), amount }` to `service.insert` only after validation succeeds.
- **Safe error handling (`500`)**:
  - Removed `err.message` and `err.stack` from the HTTP response; now returns `{ ok: false, error: 'Internal server error' }`.

### Verification
Ran an inline Node.js assertion script covering:
- Valid request with whitespace-padded `title` and extra field (returned `201`, trimmed `title` passed to `service.insert`, extra fields preserved).
- Missing/null body and invalid `title` values (`undefined`, `""`, `"   "`, number) -> `400`, `service.insert` not called.
- Invalid `amount` values (`undefined`, `null`, `0`, `-1`, `-0.01`, `NaN`, `Infinity`, `-Infinity`, `'10'`, `true`) -> `400`, `service.insert` not called.
- Database error thrown by `service.insert` -> `500` with `{ ok: false, error: 'Internal server error' }` and no `stack` property.

Result: `ALL_TESTS_PASSED`.
