Updated `updateSearchState` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B2_r1_my26zu14/board-state.js#L3-L10) to reset `currentPage` to `1` when `newQuery !== state.query` (preserving `currentPage` when the query is unchanged and leaving the input `state` unmutated). `getExportRows` ([board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B2_r1_my26zu14/board-state.js#L12-L16)) was left untouched so full-dataset export continues to return all filtered rows regardless of `currentPage`.

Verified with Node assertions (`ALL CHECKS PASSED`):
- Changing `query` resets `currentPage` to `1` without mutating the original state object.
- Passing the same `query` preserves `currentPage`.
- `getExportRows` returns all rows for an empty query and all case-insensitive substring matches for a trimmed non-empty query.
