Updated [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B0_r1_v9jrl5vq/sp_list_by_department.sql#L8-L10) to handle omitted (`NULL`) department filters while preserving the explicit column list:

```sql
  SELECT request_id, title, department_id
  FROM dbo.Requests
  WHERE (@department_id IS NULL OR department_id = @department_id);
```

### Summary of change
- Replaced `WHERE department_id = @department_id;` with `WHERE (@department_id IS NULL OR department_id = @department_id);` (and removed the obsolete bug comment) so rows with `NULL` `department_id` are included when `@department_id` is omitted/`NULL`, while filtering by exact match when a value is supplied.
- Kept the explicit `SELECT request_id, title, department_id` contract unchanged.

### Note
- No SQL Server instance or test suite is present in this workspace, so the procedure was not executed against a database.
