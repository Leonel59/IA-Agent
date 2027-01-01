I fixed all three problems in [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B0_r1_2wlq5kps/src/api/requests-controller.js). I haven't run it, and the project has no tests.

- **Blank titles:** `title` must be a non-empty string after trimming. The trimmed value is what gets saved.
- **Bad amounts:** `amount` must be a finite number greater than 0. Negative amounts, zero, `NaN` and numeric strings are all rejected.
- **Error responses:** invalid input now returns `400` with `{ ok: false, error: "Invalid request", details: [...] }`, and the service is never called. Database errors now return a generic `500` with "Internal server error". The full error is logged server-side with `console.error`, and the stack and message are no longer sent to the client.

I rejected zero because the original code comment asked for a "positive" amount. If zero should be allowed, change `amount <= 0` to `amount < 0`.
