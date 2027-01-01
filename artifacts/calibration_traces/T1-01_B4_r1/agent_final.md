Fixed `filterRequestsByStatus(rows, query, status)` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r1_m0v7scl7/src/massive/requests-board.js#L2168-L2180) to safely coerce null/undefined `row.title` (and `row.status`) to strings, match case-insensitively with trimming, and apply the optional `status` filter without altering any other code or exports.

### Report
1. **Files modified**
   - [src/massive/requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r1_m0v7scl7/src/massive/requests-board.js#L2168-L2180) — updated `filterRequestsByStatus` (+6/-2 lines).
2. **Conflicts / assumptions detected**
   - No contradiction between sources: the inline comment in `requests-board.js` (line 2167) notes that the function also ignored the optional `status` filter in addition to throwing on null/undefined `row.title`, which was fixed alongside the null-title and casing requirements.
   - Assumption: an empty, whitespace-only, `null`, or `undefined` `status` disables status filtering; no special sentinel value (e.g., `'all'`) was added.
3. **Verification command & actual result**
   - Command: `node -e "..."` importing `{ MODULE_CONFIG, filterRequestsByStatus }` from `./src/massive/requests-board.js` and asserting `MODULE_CONFIG`, non-array `rows`, empty query/status, case-insensitive `query` with trimming, `null`/`undefined` `title`, case-insensitive `status`, combined `query` + `status`, and `null` row entries.
   - Result: exit code `0`, output `ALL_CHECKS_PASSED`.
4. **Remaining limitation / unverified risk**
   - No repository test suite or UI integration harness is present in this workspace, so table rendering/caller integration was not tested.
   - If any caller passes a sentinel `status` such as `'all'` expecting unfiltered results, it would instead match only rows whose `status` equals `'all'`.
