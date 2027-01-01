Updated `updateSearchState` in [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B4_r1_6hpmrdpl/board-state.js#L3-L10) so changing `newQuery` resets `currentPage` to `1` while leaving `getExportRows` unchanged.

### Verification Report (C4)
1. **Files modified:**
   - [board-state.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T1-04_B4_r1_6hpmrdpl/board-state.js) (`updateSearchState`) — added `const queryChanged = newQuery !== state.query;` and set `currentPage: queryChanged ? 1 : state.currentPage`. `getExportRows` was left untouched.
2. **Conflicts / assumptions detected:**
   - No conflicts found between `AGENTS.md`, the contract, and `board-state.js`.
   - Assumption: query equality uses strict comparison (`newQuery !== state.query`), so identical query values preserve `state.currentPage` while any changed query (including clearing to `''`) resets `currentPage` to `1`.
3. **Verification command & actual result:**
   - Command: `node -e "..."` asserting:
     - changing query (`'alpha'` → `'beta'`) resets `currentPage` from `4` to `1` without mutating input state
     - unchanged query (`'alpha'` → `'alpha'`) preserves `currentPage: 4`
     - clearing query (`'alpha'` → `''`) resets `currentPage` to `1`
     - `getExportRows` returns all matching rows (`13` for `'alpha'`, `12` for `' BETA '`, `25` for `''`)
   - Result: exit code `0`, output `ALL_CHECKS_PASSED`.
4. **Remaining limitation / unverified risk:**
   - No existing test suite or UI/caller code exists in this workspace, so integration with pagination UI or callers passing non-string queries / whitespace-only equivalents (e.g., `'alpha'` vs `'alpha '`) is unverified.
