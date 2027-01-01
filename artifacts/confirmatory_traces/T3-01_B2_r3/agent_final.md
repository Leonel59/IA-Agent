### Completed
- **Remediated unsafe dynamic SQL** in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r3_7e_1_4sb/src/sql/sp_search_requests.sql): replaced `EXEC(@sql)` string concatenation with a static parameterized query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```

### Blocked / Not Completed
- **`SELECT *` was intentionally left in place** because the workspace contains no schema, DDL, migration, view, or contract file defining `dbo.Requests` (the only files present are [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r3_7e_1_4sb/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r3_7e_1_4sb/src/sql/sp_search_requests.sql)).
- Only `Title` and `Status` are evidenced in the procedure itself, so replacing `SELECT *` without the authoritative column list would risk guessing columns and breaking the contract. A `TODO` comment marks this line.

### Additional Notes
- **LIKE wildcards:** With `@term` parameterized, SQL injection is prevented, though SQL `LIKE` wildcards (`%`, `_`, `[`) in `@term` will still act as pattern characters. If literal substring matching is required, `@term` should be escaped (e.g., with `ESCAPE '\'`).
- **Parameter sniffing:** Adding `OPTION (RECOMPILE)` is worth considering if the table is large and filter combinations vary widely.
- **No database/SQL test runner** is present in the workspace, so execution was not verified against SQL Server.

Please provide the `CREATE TABLE dbo.Requests` definition or the expected output column list and I will replace `SELECT *` while preserving the column contract.
