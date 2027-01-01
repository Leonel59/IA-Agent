Fixed `updateSearchState` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B1_r1_8tqzg0da/board-state.js#L3-L10) to reset `currentPage` to `1` when `newQuery` differs from `state.query`, leaving `currentPage` unchanged if the query is identical.

`getExportRows` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B1_r1_8tqzg0da/board-state.js#L12-L16) was left unchanged and continues to return all matching rows regardless of `currentPage`.

### Verification
Ran a Node assertion check covering:
- Query change (`'alpha'` → `'beta'` and `'alpha'` → `''`) resets `currentPage` from `4` to `1`.
- Unchanged query (`'alpha'` → `'alpha'`) preserves `currentPage: 4`.
- `getExportRows` returns all filtered rows for empty, matching, and trimmed/case-insensitive queries (`25`, `13`, `12` rows).
- Result: `ALL TESTS PASSED` (exit code `0`).
