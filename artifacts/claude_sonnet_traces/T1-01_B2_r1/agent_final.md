I fixed the crash in `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B2_r1__xzv9u64/src/massive/requests-board.js#L2173). I haven't run any tests or the filter itself.

The function called `row.title.toLowerCase()` directly, so it threw when `title` was null or undefined. It now uses `String(row.title || '').toLowerCase()`. A row with no title no longer throws, and it is simply left out whenever a search query is set.

Matching was already case-insensitive, because both the query and the title were lowercased. So the "casing differs" reports most likely came from the crash rather than from a separate casing bug.

A comment above the function says it also ignores its `status` argument. I left that alone because you asked for a minimal fix, but it could also explain missed rows. I can add status filtering if you want it.
