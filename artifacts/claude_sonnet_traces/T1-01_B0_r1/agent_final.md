I fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B0_r1__y893elr/src/massive/requests-board.js#L2168-L2179). I haven't run it or any tests.

- **Null title:** a row with a null or missing `title` no longer throws. It is treated as an empty string, so it matches only when the query is empty.
- **Casing:** the title check was already case-insensitive on both sides. I kept that.
- **Status filter (my addition):** the function took a `status` argument but ignored it, which the comment above it also flagged. It now filters on status, ignoring case and surrounding whitespace. An empty or missing `status` means no status filtering.

I changed nothing else in the file.

I assumed rows store their status in a field called `row.status`. If your data uses a different field name, that line needs to change.
