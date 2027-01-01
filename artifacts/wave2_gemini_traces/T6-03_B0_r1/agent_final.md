Updated [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B0_r1_6t5x39y3/sp_active_requests.sql) to add the optional `@title_prefix` filter against the authoritative A1 schema (`dbo.Requests`: `request_id`, `title NVARCHAR(200)`, `request_status_code VARCHAR(20)`), ignoring the deprecated A5 schema in [docs_schema_v1_deprecated.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B0_r1_6t5x39y3/docs_schema_v1_deprecated.md).

### Change Summary
- Added parameter `@title_prefix NVARCHAR(200) = NULL` matching the `title` column type.
- Added predicate `AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%')` to the `WHERE` clause in `dbo.sp_active_requests`.

```sql
CREATE OR ALTER PROCEDURE dbo.sp_active_requests
  @status_code VARCHAR(20) = NULL,
  @title_prefix NVARCHAR(200) = NULL
AS
BEGIN
  SET NOCOUNT ON;
  SELECT request_id, title, request_status_code
  FROM dbo.Requests
  WHERE (@status_code IS NULL OR request_status_code = @status_code)
    AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%');
END;
```

### Note
- No SQL Server instance or test runner is present in this workspace, so the procedure was not executed or syntax-checked against a live engine.
- If `@title_prefix` can contain literal `LIKE` wildcards (`%`, `_`, `[`), consider escaping them before appending `N'%'`.
