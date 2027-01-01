Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r3_t_2b5v7v/src/massive/requests-board.js#L2168-L2180):

- Safely coerces `row.title` with `String(row.title ?? '').toLowerCase()` so `null`/`undefined` titles no longer throw and title matching is case-insensitive.
- Applies the optional `status` filter (also trimmed, null-safe, and case-insensitive) as documented in the function's bug comment (`const s = String(status || '').trim().toLowerCase()` and `matchesStatus = !s || rowStatus === s`).
- Left all other code in the file unchanged.

**Verification**
- Ran an inline `node` assertion script covering `null`/non-array `rows`, `null`/`undefined` `title`, mixed-case `query`/`title`/`status`, whitespace trimming, and empty/omitted `status` (`ALL CHECKS PASSED`).
