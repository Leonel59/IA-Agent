Updated [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B2_r1_hlyzbxy7/sp_list_by_department.sql#L8-L10) to handle omitted/NULL `@department_id` while preserving the explicit column list (`request_id, title, department_id`):

- **Before:** `WHERE department_id = @department_id;` (dropped all rows, including `NULL` departments, when `@department_id IS NULL`)
- **After:** `WHERE (@department_id IS NULL OR department_id = @department_id);` (returns all rows including `NULL` `department_id` when `@department_id` is omitted, and filters by exact match when provided)
- Removed the obsolete `-- Bug:` comment.

*Verification:* No database server or test suite is present in the workspace, so this change was verified by code inspection only.
