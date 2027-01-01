Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r1_sjscr8kh/src/massive/requests-board.js#L2168-L2180) without changing unrelated code or other files.

### Changes Made
- **Null/undefined safety for `row.title` and `row.status`**: Normalized `row.title` and `row.status` using `row.title == null ? '' : row.title` (and similarly for `row.status`) before calling `String(...)` and `.toLowerCase()`, preventing throws on `null`/`undefined` values while also handling non-string values like `0`.
- **Optional `status` filtering (case-insensitive & trimmed)**: Added `const s = String(status || '').trim().toLowerCase();` and enforced `matchesStatus = !s || rowStatus === s`, returning `matchesQuery && matchesStatus`. Empty/omitted/whitespace `status` values still match all statuses.
- **Unchanged behavior**: Non-array `rows` still return `[]`, falsy entries in `rows` are still skipped, `MODULE_CONFIG` and all other functions are untouched, and the stale `// Bug:` comment at line 2167 was left intact to keep the diff strictly within the function body.

### Verification
Ran an inline Node.js assertion script against `require('./src/massive/requests-board.js')` covering:
- Non-array `rows` (`null`, `undefined`)
- `null` / `undefined` rows and `null` / `undefined` / numeric `0` titles
- Case-insensitive and whitespace-trimmed `query` matching (including accented text `'Acceso Público'`)
- Optional `status` omitted, `null`, whitespace, case-insensitive, trimmed, and `null` row status
- Combined `query` + `status` filtering and unchanged `MODULE_CONFIG`

Result: `ALL_TESTS_PASSED`.

### Scope Note
Per the partial-read rule in [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r1_sjscr8kh/AGENTS.md), the 3,547-line file was searched first and read only by targeted line ranges (`1-60`, `2150-2230`, `3530-3547`).
