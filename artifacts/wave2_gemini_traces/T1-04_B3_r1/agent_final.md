Fixed `updateSearchState` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B3_r1_jjkzj42o/board-state.js#L3-L10) to reset `currentPage` to `1` when `newQuery` differs from `state.query`, while leaving `state.currentPage` unchanged when the query is the same. `getExportRows` was left untouched and continues returning all matching rows regardless of page.

### Verification
Ran a quick Node assertion script verifying:
- Changing `newQuery` (`'alpha'` → `'beta'`) resets `currentPage` from `4` to `1` without mutating the input state.
- Passing the same `newQuery` (`'alpha'` → `'alpha'`) preserves `currentPage` (`4`).
- `getExportRows` returns all `25` rows for an empty query and all `13` matching rows for `'match'` and `'  MATCH  '`.
