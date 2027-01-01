Fixed `filterRequestsByStatus(rows, query, status)` minimally in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r1_0ag0fzl2/src/massive/requests-board.js#L2168-L2180).

### Changes Made
- **Null-safe `title` handling**: Coerces `row.title == null ? '' : row.title` before calling `.toLowerCase()`, preventing crashes when `title` is `null` or `undefined` (and avoiding dropping falsy non-null values like `0`).
- **Case-insensitive `query` matching**: Normalizes both `query` (`query == null ? '' : query`, trimmed and lowercased) and `title` (lowercased) before matching.
- **Optional case-insensitive `status` filtering**: Matches `row.status` (null-safe, trimmed, lowercased) against `status` (trimmed, lowercased), matching all rows when `status` is empty/omitted or `'all'`. This aligns with both the active contract and the source comment at [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r1_0ag0fzl2/src/massive/requests-board.js#L2167) noting that the previous implementation ignored the optional `status` filter.
- **Scope preserved**: No other functions, `MODULE_CONFIG`, or exports (`{ MODULE_CONFIG, filterRequestsByStatus }`) were modified, and no extra files were created. The pre-existing `// Bug:` comment on line 2167 was left untouched to keep the diff minimal.

### Verification
Ran an inline Node assertion check verifying:
- `MODULE_CONFIG` unchanged (`{ pageSize: 20, maxRetries: 2, locale: 'es-HN' }`)
- Non-array `rows` returns `[]`
- `null`/`undefined` rows are excluded; rows with `null`/`undefined` `title` or `status` do not throw and are included when unfiltered
- Case-insensitive, whitespace-trimmed matching for both `query` and `status` (including `''`, `null`, `undefined`, `'all'`, `'ALL'`)
- Combined `query` + `status` filtering and numeric `title: 0` matching
- Result: `ALL ASSERTIONS PASSED`
