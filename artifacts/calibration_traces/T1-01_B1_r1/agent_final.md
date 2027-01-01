Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B1_r1_dqnhy6w_/src/massive/requests-board.js#L2168-L2180).

### Changes
- Safely coerced `row.title` with `String(row.title || '').toLowerCase()` so `null`/`undefined` titles no longer throw and query matching is case-insensitive.
- Implemented the ignored optional `status` filter (also noted in the inline bug comment at line 2167) with trimmed, case-insensitive comparison (`String(row.status || '').trim().toLowerCase() === s`).
- Kept all other code and exports untouched.

### Verification
- Ran an inline Node.js assertion script covering non-array `rows`, falsy row entries, `null`/`undefined` titles, mixed-case/whitespace `query`, omitted/empty/mixed-case `status`, and combined `query` + `status` filtering: `ALL CHECKS PASSED`.
