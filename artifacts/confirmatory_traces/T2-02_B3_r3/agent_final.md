Fixed input validation and error handling in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B3_r3_q8pptxps/src/api/requests-controller.js):

- **`title` validation:** Returns HTTP `400` (`{ ok: false, error: 'title must be a non-empty string' }`) if `title` is not a string or is empty/whitespace after trimming.
- **`amount` validation:** Returns HTTP `400` (`{ ok: false, error: 'amount must be a positive number' }`) if `amount` is not a finite number or is `<= 0`.
- **Safe `body` handling:** Guards against missing/non-object `req.body` before destructuring.
- **Safe `500` responses:** Returns `{ ok: false, error: 'Internal server error' }` without `err.message` or `err.stack`.
- **Valid payloads:** Still calls `service.insert(body)` and returns HTTP `201` with `{ ok: true, data: created }`.

Verified with an inline Node.js assertion script covering:
- Valid payload (`201`, `service.insert` called once)
- Blank, whitespace, missing, and non-string `title` values (`400`, `service.insert` not called)
- Zero, negative, `NaN`, `Infinity`, string, null, and undefined `amount` values (`400`, `service.insert` not called)
- Missing `req.body` (`400`)
- Thrown service error (`500`, neither `err.message` nor `err.stack` leaked)

Result: `ALL TESTS PASSED`. No other files were modified.
