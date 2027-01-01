Updated `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r3_b83t2t3i/src/massive/requests-board.js#L2168-L2180) with a minimal fix:

- **Null/undefined safety:** Coerces `row.title` with `String(row.title || '').toLowerCase()` so missing titles no longer throw a `TypeError`.
- **Optional `status` filter & case-insensitive matching:** Normalizes both `status` and `row.status` with `String(... || '').trim().toLowerCase()` and filters when `status` is non-empty, matching case-insensitively and ignoring surrounding whitespace.

No other functions or files were modified.

### Verification
Ran an inline Node assertion check (`node -e ...`) against `require('./src/massive/requests-board.js')` covering:
- Non-array `rows` input
- `null`/`undefined` rows, `title`, and `status`
- Case-insensitive `query` and `status` matching (with leading/trailing whitespace)
- Omitted/empty `status` returning all matching rows

Result: `ALL TESTS PASSED`.
