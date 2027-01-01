Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r2_dlrqsfwj/src/massive/requests-board.js#L2168-L2180):

- Safely coerces `row.title` with `String(row.title ?? '').toLowerCase()` so `null`/`undefined` titles no longer throw and title matching is case-insensitive.
- Applies the optional `status` filter case-insensitively and trimmed (`String(status || '').trim().toLowerCase()` against `String(row.status ?? '').trim().toLowerCase()`), matching the existing bug note in the file without changing unrelated code.

**Verification:** Ran a Node assertion script covering `null`/`undefined` titles, mixed casing on `query`/`title`/`status`, whitespace trimming, `null` rows, and non-array input (`node -v` v22.22.0): all assertions passed.
