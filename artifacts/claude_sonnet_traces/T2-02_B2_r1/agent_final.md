I fixed `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B2_r1_gdtulkqz/src/api/requests-controller.js). I only checked that the module loads. I didn't exercise the endpoint, and there are no tests in the repo.

- **Blank titles:** `title` must be a string that isn't empty after trimming. The title is trimmed before it's saved.
- **Bad amounts:** `amount` must be a finite number greater than 0. That also rejects zero, strings and `NaN`, not just negatives. I read "positive numeric amount" from the comment in the original code.
- **Validation failures:** these now return `400` with `{ ok: false, error: 'Validation failed', details: [...] }`. The database is never called in that case.
- **Database errors:** the client now gets `500` with `{ ok: false, error: 'Internal server error' }`. The error message and stack are no longer in the response. The full error is logged on the server with `console.error`.

If you want `amount: 0` to be allowed, change the check to `< 0`.
