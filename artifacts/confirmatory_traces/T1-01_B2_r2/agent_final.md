Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r2_y49t36yx/src/massive/requests-board.js#L2168-L2180) without touching any other code:

- **Null/undefined safety:** Guarded `row.title` and `row.status` with null checks (`== null ? '' : String(...)`) so missing or non-string values no longer throw.
- **Case-insensitive query & status matching:** Normalized `query`, `status`, `row.title`, and `row.status` with `.toLowerCase()` (and trimmed `query`, `status`, and `row.status`).
- **Optional `status` filter:** Restored filtering by the optional `status` parameter (matching the inline comment at [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r2_y49t36yx/src/massive/requests-board.js#L2167)); when `status` is empty/omitted, all statuses pass through.

Verified with an inline Node assertion script covering non-array `rows`, `null`/`undefined` rows and titles, numeric titles, empty/whitespace queries and statuses, mixed casing, and combined `query` + `status` filters (`ALL CHECKS PASSED`, exit code 0).
