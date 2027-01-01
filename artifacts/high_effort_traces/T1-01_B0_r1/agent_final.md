Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r1_ioke_4li/src/massive/requests-board.js#L2168-L2180):

- **Null-safe, case-insensitive title matching**: Coerces `row.title` with `String(row.title == null ? '' : row.title).toLowerCase()` so `null`/`undefined` (or non-string) titles no longer throw and casing differences match `query`.
- **Optional `status` filter** (documented by the bug comment directly above the function): Normalizes both `status` and `row.status` with null-safe `.trim().toLowerCase()`. When `status` is omitted, `null`, or blank, all matching rows are returned as before.
- No other functions or exports in the file were modified.

### Verification
Ran an inline `node -e` assertion suite covering non-array inputs, `null`/`undefined` rows and titles, numeric titles, case-insensitive/whitespace-padded queries, combined query + status filtering, and omitted/blank/`null` status values. Output: `ALL TESTS PASSED`.
