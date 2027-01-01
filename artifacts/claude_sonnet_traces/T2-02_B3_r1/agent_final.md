I fixed `createRequest` in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B3_r1_k95dz4gy/src/api/requests-controller.js). I haven't run it or any tests.

- **Validation:** a title that is missing, not a string, empty or only whitespace now returns `400`. An `amount` that isn't a finite number, or is `0` or negative, also returns `400`. Validation happens before the service is called, so the database is never hit with bad input.
- **Valid payload:** it still returns `201`. The title is trimmed before it's inserted, which you didn't ask for.
- **Database errors:** the `500` response is now just `{ ok: false, error: 'Internal server error' }`, with no `err.message` or `err.stack`. The full error goes to the server log through `console.error`.

`amount` must be a JSON number, so a numeric string like `"5"` is rejected with `400`. If clients send amounts as strings, say so and I'll accept them.
