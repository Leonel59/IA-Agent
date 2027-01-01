Updated `updateSearchState` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B0_r1_eyq657nr/board-state.js#L3-L16) so that `currentPage` resets to `1` whenever `newQuery !== state.query`, while preserving `currentPage` when the query is unchanged and avoiding mutation of the input `state`.

Left `getExportRows` unchanged so full-dataset export continues to return all matching rows regardless of `currentPage`.

### Verification
Ran a Node assertion check covering:
- Changing `query` (`'foo'` → `'bar'` and `'foo'` → `''`) resets `currentPage` to `1` and preserves other state fields.
- Keeping the same `query` (`'foo'` → `'foo'`) preserves `currentPage: 4`.
- Input `state` is not mutated.
- `getExportRows` returns all filtered rows (`13` matching `'alpha'`, `25` for `''`).

Result: `ALL ASSERTIONS PASSED` (exit code `0`).
