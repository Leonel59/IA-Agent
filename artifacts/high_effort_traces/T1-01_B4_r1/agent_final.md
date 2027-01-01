Fixed `filterRequestsByStatus(rows, query, status)` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r1_sx484h_g/src/massive/requests-board.js#L2168-L2181) to handle null/undefined/non-string `title` values safely, match `query` case-insensitively, and apply the optional case-insensitive `status` filter without altering `MODULE_CONFIG` or any other code.

### Structured Verification Report (C4)

1. **Files modified**
   - [src/massive/requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r1_sx484h_g/src/massive/requests-board.js#L2168-L2181) — replaced only the body of `filterRequestsByStatus` (`+8/-3` lines; 3,552 total lines). Kept all marker comments, `MODULE_CONFIG`, and `module.exports` unchanged.

2. **Conflicts / assumptions detected**
   - **Source comment vs. prompt scope:** The user prompt and C3 contract specifically highlight null `title` tolerance and case-insensitive matching, whereas the A1 inline comment immediately above the function ([requests-board.js:L2167](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r1_sx484h_g/src/massive/requests-board.js#L2167)) states: `Bug: ignores optional status filter and throws if row.title is null/undefined.` Per the A1 authority hierarchy and function signature, optional `status` filtering was also fixed (trimmed, case-insensitive, null-safe on `row.status`); when `status` is omitted, `null`, `undefined`, or whitespace-only, no status filter is applied.
   - **Stale inline comment:** Line 2167 (`// Bug: ...`) was left untouched to keep the edit strictly minimal.
   - **No sentinel values assumed:** Values such as `'all'` are not treated as wildcards for `status`, because no spec defines a sentinel value.

3. **Verification command & actual result**
   - No test runner, `package.json`, or git repo exists in the workspace; ran `node --check` and an inline Node `assert` script (`node v22.22.0`) against `src/massive/requests-board.js`:
     ```powershell
     node --check src/massive/requests-board.js; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; @'
     ... (21 assert.deepStrictEqual checks covering exports, MODULE_CONFIG, non-array rows, null/undefined rows, null/undefined/numeric/0/mixed-case/accented titles, trimmed case-insensitive query & status, and combined filters) ...
     '@ | node -
     ```
   - **Actual result:** Exit code `0`, stdout: `PASS: 17 assertion groups succeeded`.

4. **Remaining limitations / unverified risks**
   - Because no repository test suite or callers exist in this workspace, integration behavior with upstream UI/API callers was not exercised (e.g., if any caller passes a literal sentinel like `status = 'all'` or relies on `toLocaleLowerCase('es-HN')` instead of `.toLowerCase()`).
   - Non-ASCII Unicode normalization/diacritic folding (e.g., matching `'arbol'` against `'Árbol'`) is not performed, preserving existing substring-match semantics.
