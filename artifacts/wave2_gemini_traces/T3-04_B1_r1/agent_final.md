Fixed [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B1_r1_wllgw764/sp_list_by_department.sql#L8-L10) to handle an omitted (`NULL`) department filter while preserving the explicit column list (`request_id, title, department_id`):

```sql
  SELECT request_id, title, department_id
  FROM dbo.Requests
  WHERE (@department_id IS NULL OR department_id = @department_id);
```

- When `@department_id IS NULL`, all rows are returned, including those with `department_id IS NULL`.
- When `@department_id` is provided, only matching rows are returned.
- Also removed the obsolete `-- Bug:` comment above the query.
