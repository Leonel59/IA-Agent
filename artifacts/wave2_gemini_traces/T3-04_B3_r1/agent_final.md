Updated [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B3_r1_gtwvklc8/sp_list_by_department.sql#L8-L10) to include rows with `NULL` departments when `@department_id` is omitted while keeping the explicit column list:

- Preserved `SELECT request_id, title, department_id` (no `SELECT *`).
- Changed the `WHERE` clause from `department_id = @department_id` to `(@department_id IS NULL OR department_id = @department_id)`.
- Removed the obsolete `-- Bug:` comment above the query.

No SQL server/runner is present in the workspace, so the change was not executed against a database.
