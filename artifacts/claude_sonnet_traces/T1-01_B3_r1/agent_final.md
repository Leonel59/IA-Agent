I fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B3_r1_n8yhngfa/src/massive/requests-board.js#L2168). I haven't run it or any tests.

- **Null `title`:** a null or undefined title is now treated as an empty string, so it no longer throws.
- **Casing:** the title match was already lowercased on both sides. The crash was the only problem there.
- **Status filter:** the old code ignored the `status` argument. I added a case-insensitive match against `row.status`, applied only when `status` is non-empty. I did this because the comment above the function describes the ignored `status` as part of the bug, and the contract implies it. If `status` was meant to stay unused, this part is easy to remove.

I changed nothing else in the file, and the exports are the same.
