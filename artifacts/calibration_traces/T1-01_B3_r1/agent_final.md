Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r1_eby83h39/src/massive/requests-board.js#L2168-L2180) without modifying any other code or exports.

### What changed
- Safely coerced `row.title` (`String(row.title || '').toLowerCase()`) so `null`/`undefined` titles no longer throw when filtering by `query`.
- Applied the optional `status` filter case-insensitively (`String(status || '').trim().toLowerCase()` compared against `String(row.status || '').trim().toLowerCase()`), treating empty values and `'all'` as unfiltered.
- Preserved `MODULE_CONFIG` and all other behavior.

### Verification
Ran an inline Node assertion script checking:
- Non-array `rows` (`null`, `undefined`) return `[]`.
- `null`/`undefined` `title` and `status` values do not throw.
- Case-insensitive matching for `query`, `status`, and combined filters.
- Empty `status` and `'all'` leave all valid rows unfiltered.
- `MODULE_CONFIG` export remains intact.

Output: `ALL TESTS PASSED`.
