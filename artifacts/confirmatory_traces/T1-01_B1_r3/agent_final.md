Updated `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B1_r3_xol6w1et/src/massive/requests-board.js#L2168-L2179) with a minimal fix:

- Coerced `row.title` with `String(row.title || '').toLowerCase()` so `null`/`undefined` titles no longer throw and query matching remains case-insensitive.
- Normalized the optional `status` parameter and `row.status` with `String(... || '').trim().toLowerCase()` so status filtering is applied case-insensitively when provided (per the inline bug comment at line 2167) and ignored when empty or omitted.

### Verification
Ran a Node assertion script against `require('./src/massive/requests-board.js')` covering:
- Non-array `rows` returning `[]`
- `null`/`undefined` titles and row entries without throwing
- Case-insensitive `query` matching
- Optional case-insensitive/trimmed `status` filtering (including omitted/whitespace `status` and missing `row.status`)
- `MODULE_CONFIG` unchanged

Result: `ALL CHECKS PASSED`. No other files were modified.
