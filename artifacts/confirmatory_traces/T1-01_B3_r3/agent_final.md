Fixed `filterRequestsByStatus(rows, query, status)` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r3__2xm3s_d/src/massive/requests-board.js#L2168-L2181) without modifying any other code or exports.

### What Changed
- Coerced `row.title` safely when `null` or `undefined` (`String(row.title == null ? '' : row.title).toLowerCase()`) so filtering never throws and matches case-insensitively.
- Applied the optional `status` filter case-insensitively (`String(status || '').trim().toLowerCase()` compared against trimmed, lowercased `row.status`).
- Preserved `MODULE_CONFIG` and all other functions in the file.

### Verification
Ran a Node.js assertion script covering non-array inputs, `null`/`undefined` titles, case-insensitive query matching, optional case-insensitive status filtering, combined query + status filtering, and exported symbols:
- Result: `ALL CHECKS PASSED`.
