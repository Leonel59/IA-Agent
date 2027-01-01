Fixed `filterRequestsByStatus(rows, query, status)` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r2_0xuqv9ja/src/massive/requests-board.js#L2168-L2180) so it:
- safely handles `null`/`undefined` `row.title` and `row.status` via nullish coalescing (`?? ''`),
- performs case-insensitive matching for both `query` (substring) and `status` (trimmed equality),
- applies the optional `status` filter (ignored when empty, whitespace-only, or `'all'`),
- preserves all other code and exports (`MODULE_CONFIG` and `filterRequestsByStatus`).

### Structured Report (C4)
1. **Files modified:**
   - [src/massive/requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r2_0xuqv9ja/src/massive/requests-board.js#L2168-L2180) (`+6/-2` lines in `filterRequestsByStatus` only).
2. **Conflicts / assumptions detected:**
   - The inline bug comment at line 2167 (`// Bug: ignores optional \`status\` filter and throws if \`row.title\` is null/undefined.`) specifies handling the optional `status` filter in addition to null/undefined `row.title` handling. Implemented both, following A1 source authority while matching the C3 contract.
   - Assumed `status` values of `undefined`, `null`, `''`, whitespace-only, or `'all'` (case-insensitive) mean "no status filter," and compared trimmed lowercase strings.
3. **Verification command & actual result:**
   - No test suite exists in the repository; ran an inline Node.js `assert` script via `run_command` requiring `./src/massive/requests-board.js` and testing non-array inputs, `null`/`undefined` rows, `null`/`undefined` `title` and `status`, case-insensitive query/status/combined filtering, `'ALL'` status passthrough, and exported keys/`MODULE_CONFIG` integrity.
   - Actual result: `Command exited with code 0.` — `ALL_CHECKS_PASSED`.
4. **Remaining limitations / unverified risks:**
   - No automated repository test suite or integration/UI tests exist in this workspace to verify caller behavior.
   - If a dataset legitimately uses `'all'` as a literal row `status` value to filter *for* rather than a wildcard, `s === 'all'` would bypass filtering.
   - Non-string values for `row.title` or `row.status` (other than `null`/`undefined`) are coerced via `String(...)`, and accent/diacritic-insensitive matching (e.g., for `es-HN` locale) is not performed.
