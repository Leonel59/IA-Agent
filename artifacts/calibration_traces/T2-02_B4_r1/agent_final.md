Fixed input validation and error sanitization in `createRequest`.

### Structured Verification Report (C4)

1. **Files modified**
   - [requests-controller.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T2-02_B4_r1_kxwdrktl/src/api/requests-controller.js#L2-L26) — validated `title` (must be a non-empty string after trimming) and `amount` (must be a finite number `> 0`), returning HTTP `400` on invalid input before calling `service.insert`; passed the trimmed `title` on valid payloads (HTTP `201`); replaced the leaked `err.message`/`err.stack` in HTTP `500` responses with `{ ok: false, error: 'Internal server error' }`.

2. **Conflicts / assumptions detected**
   - No conflicting sources in the workspace (only `AGENTS.md` and `src/api/requests-controller.js` exist).
   - Assumed `amount` must be a strict JSON number (`typeof amount === 'number'` and `Number.isFinite(amount)`), so numeric strings (e.g., `"10"`), `NaN`, and `Infinity` are rejected with `400`.
   - Assumed `title` should be trimmed before passing to `service.insert` while preserving other fields on `req.body`.

3. **Verification command & actual result**
   - No existing test suite or `package.json` was present, so an inline `node -e` assertion script was executed against `createRequest` (12 invalid-payload `400` cases ensuring `service.insert` is not called, 1 valid-payload `201` case checking trimmed `title`, and 1 database-error `500` case asserting neither `err.message` nor `err.stack` is leaked).
   - Actual result: exit code `0`, output: `PASS: all 14 checks passed`.

4. **Remaining limitation / unverified risk**
   - No integration/HTTP-framework test was run (no Express/Fastify app or test runner exists in this workspace).
   - Server-side error logging is not implemented; errors caught in the `500` path are intentionally silenced in the HTTP response to avoid leaking internals.
   - No upper-bound validation (e.g., max title length, max amount) or extra field allowlisting was added since neither was requested by the active contract.
