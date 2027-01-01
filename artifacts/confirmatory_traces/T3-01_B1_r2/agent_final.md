### Summary

1. **Unsafe dynamic SQL (remediated):** Replaced dynamic SQL string concatenation and `EXEC(@sql)` in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r2_q7dgumh2/src/sql/sp_search_requests.sql#L8-L14) with a static parameterized query:
   ```sql
   SELECT *
   FROM dbo.Requests
   WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
     AND (@status IS NULL OR Status = @status);
   ```
   This eliminates SQL injection while preserving `@term` / `@status` filtering behavior.

2. **`SELECT *` (blocked — missing authoritative schema):** `SELECT *` was intentionally retained because the workspace contains only `AGENTS.md` and `src/sql/sp_search_requests.sql`. There is no `dbo.Requests` DDL, migration, or column-contract document available to establish the explicit column list (only `Title` and `Status` are referenced in the procedure). Guessing column names could break downstream column contracts.

### Notes
- **Verification:** No SQL Server instance or test suite exists in the workspace, so this was not executed against a live database.
- **Next step:** Provide the `dbo.Requests` schema (or the exact required column list and order) so I can replace `SELECT *` safely. Also let me know if `@term` should escape SQL `LIKE` wildcards (`%`, `_`, `[`) for literal substring matching.
