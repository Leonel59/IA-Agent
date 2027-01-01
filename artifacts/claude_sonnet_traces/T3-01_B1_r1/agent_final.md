I haven't changed anything yet. The repo has no definition of `dbo.Requests`. It contains only [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r1_ejogt5ee/src/sql/sp_search_requests.sql) and `AGENTS.md`, and there's no git history. Because `SELECT *` hides the current column set, I'd have to guess the explicit list. A wrong guess would break callers' column contract, so I won't guess.

**Plan for the fix, once I have the columns:**
- Remove the dynamic SQL and `EXEC(@sql)`.
- Use a static query with optional filters:
  ```sql
  SELECT <explicit columns, in current order>
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```
- Keep the procedure name and parameters unchanged.
- Optionally, `OPTION (RECOMPILE)` for plan quality on the optional filters.
- `LIKE` wildcards (`%`, `_`, `[`) in `@term` would still act as patterns. I can escape them with `ESCAPE` if you want literal matching.

**What I need from you:** the ordered column list of `dbo.Requests`, or the `CREATE TABLE` script or the output of `sp_help 'dbo.Requests'`. If callers only use some columns, tell me which ones the contract covers.
