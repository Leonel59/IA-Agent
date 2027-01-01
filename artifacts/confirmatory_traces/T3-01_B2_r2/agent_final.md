I remediated the SQL injection vulnerability in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r2__79uzcua/src/sql/sp_search_requests.sql), while leaving `SELECT *` intact for now because the `dbo.Requests` schema is not present in the workspace.

### Completed
- **Eliminated unsafe dynamic SQL ([sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r2__79uzcua/src/sql/sp_search_requests.sql#L8-L13))**: Replaced string concatenation and `EXEC(@sql)` with a parameterized static query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```
  - Preserves existing `NULL` handling for `@term` and `@status`.
  - Prevents SQL injection through `@term` and `@status`.

### Blocked / Needs Input
- **Replacing `SELECT *` requires the `dbo.Requests` schema**: Only `AGENTS.md` and `src/sql/sp_search_requests.sql` exist in the workspace, and `sp_search_requests.sql` only references `Title` and `Status`. Without the table DDL or an explicit column contract, replacing `SELECT *` would require guessing column names and risks breaking callers.

Please share:
1. The exact column list (or `CREATE TABLE dbo.Requests` DDL) to preserve in the `SELECT` projection.
2. Whether `LIKE` wildcard characters (`%`, `_`, `[`) in `@term` should be escaped for literal matching (if so, I can add `ESCAPE '\'` handling).
