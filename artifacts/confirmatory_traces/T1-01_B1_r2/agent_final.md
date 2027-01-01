Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B1_r2_6d__mmui/src/massive/requests-board.js#L2168-L2181).

### Changes made
- Safely coerced `row.title` when `null`/`undefined` (`String(row.title == null ? '' : row.title).toLowerCase()`) before calling `.includes(q)` so missing titles no longer throw and matching is case-insensitive.
- Also applied the optional `status` filter (which was previously ignored, as noted in the adjacent comment) with trimming and case-insensitive comparison (`String(row.status == null ? '' : row.status).trim().toLowerCase() === s`). When `status` is omitted/empty, all statuses match.

### Verification
Ran an inline Node.js assertion script against `require('./src/massive/requests-board.js').filterRequestsByStatus` covering:
- non-array `rows` (`null`)
- empty query
- case-insensitive and whitespace-trimmed `query`
- `title: null` / `title: undefined` and `null`/`undefined` row entries
- optional `status` filtering with mixed casing (`'open'` vs `'OPEN'`/`'Open'`) and `status: null`

Result: `ALL TESTS PASSED` (exit code 0).
