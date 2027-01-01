I fixed all three problems in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B1_r1_djy0fwtd/src/api/requests-controller.js). I haven't run it, and the workspace has no tests.

- **Blank titles:** `title` must be a non-empty string after trimming. The trimmed title is what gets saved.
- **Bad amounts:** `amount` must be a finite number greater than 0. That rejects negative amounts, zero, and non-numeric values. I chose to reject zero because the original code comment asked for a "positive" amount. If zero should be allowed, change the check from `<= 0` to `< 0`.
- **Invalid input response:** these requests now get a `400` with `{ ok: false, error: 'Validation failed', details: [...] }`, and the service is never called.
- **Database errors:** the client now gets a generic `500` with `{ ok: false, error: 'Internal server error' }`, with no message or stack trace. The full error goes to `console.error` on the server. Swap in your own logger if you have one.
