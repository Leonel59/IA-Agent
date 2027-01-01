Fixed `filterRequestsByStatus(rows, query, status)` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r2_0dbztbv5/src/massive/requests-board.js#L2168-L2180):

- Coerced `row.title` with `String(row.title || '').toLowerCase()` so `null`/`undefined` titles no longer throw and query matching is case-insensitive.
- Restored the optional `status` filter using normalized case-insensitive matching (`String(status || '').trim().toLowerCase()` vs. `String(row.status || '').trim().toLowerCase()`).
- Left all other code and exports (`MODULE_CONFIG`) untouched.

### Verification
Ran a Node.js assertion script covering:
- Non-array inputs (`null`, `undefined`) returning `[]`.
- Rows with `null`/`undefined` titles and `null` rows.
- Case-insensitive and whitespace-trimmed `query` matching.
- Optional case-insensitive `status` filtering alone and combined with `query`.
- `MODULE_CONFIG` export preservation.
