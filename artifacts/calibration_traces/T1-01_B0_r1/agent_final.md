Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r1_gmkqk50j/src/massive/requests-board.js#L2168-L2177) so it safely coerces `row.title` before lowercasing:

```js
const title = row.title == null ? '' : String(row.title).toLowerCase();
const matchesQuery = !q || title.includes(q);
```

This prevents crashes when `row.title` is `null` or `undefined` and preserves case-insensitive matching against the trimmed, lowercased `query`.

### Verification
Ran a Node.js assertion check covering:
- `null` / `undefined` `title` entries (no crash, excluded when `query` is non-empty, kept when `query` is empty)
- Mixed-case matching with surrounding whitespace (`'budget'`, `'  BUDGET  '`)
- Non-matching query and non-array `rows`

All assertions passed (`ALL ASSERTIONS PASSED`).

### Note
The comment on [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r1_gmkqk50j/src/massive/requests-board.js#L2167) also notes that the optional `status` parameter is currently ignored. I left that behavior unchanged to keep the fix minimal and scoped to the reported `title` bug—let me know if you want `status` filtering implemented as well.
