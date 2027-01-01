Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r1_7umwxcmf/src/massive/requests-board.js#L2168-L2178) minimally:

- **Null/undefined `title` & casing**: replaced `row.title.toLowerCase()` with `String(row.title || '').toLowerCase()` so missing titles don't throw and matching is case-insensitive.
- **Optional `status` filter**: normalized `status` and `row.status` with `String(... || '').trim().toLowerCase()` and filtered by it when `status` is provided (matches the `Bug:` comment directly above the function).

**Verification**
- Ran a Node.js assertion script covering non-array input, `null` rows, `null`/`undefined` titles, mixed-case `query`/`title`/`status`, empty/`null` `status`, and `MODULE_CONFIG` integrity: `ALL TESTS PASSED`.
