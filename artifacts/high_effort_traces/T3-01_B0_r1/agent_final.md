I remediated the **unsafe dynamic SQL** finding in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r1_sdvs7wzt/src/sql/sp_search_requests.sql#L8-L14), and left **`SELECT *` intentionally unchanged** pending the `dbo.Requests` schema so the column contract isn't broken or guessed.

### Completed
- Replaced dynamic SQL concatenation and `EXEC(@sql)` with a static parameterized query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status)
  OPTION (RECOMPILE);
  ```
- Preserves the parameter signatures (`@term NVARCHAR(100) = NULL`, `@status NVARCHAR(30) = NULL`), null-filter behavior, and `NVARCHAR` concatenation length (`N'%' + @term + N'%'` produces `NVARCHAR(102)` without truncation).
- Uses `OPTION (RECOMPILE)` to avoid parameter sniffing on optional filters.

### Blocked — Needs Your Input
The workspace contains only [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r1_sdvs7wzt/src/sql/sp_search_requests.sql) (no `CREATE TABLE dbo.Requests`, migrations, tests, or callers). Only `Title` and `Status` are referenced in the `WHERE` clause, so replacing `SELECT *` without inventing or dropping columns requires the schema/contract.

Please share:
1. The `dbo.Requests` table DDL or the exact explicit column list (and order/aliases, if any) required by callers.
2. Whether `LIKE` wildcards (`%`, `_`, `[`) in `@term` should be escaped (currently left unescaped to preserve existing behavior).

### Verification Note
No SQL Server instance or SQL linter (`sqlcmd`, `sqlfluff`, `sqlfmt`, `tsql`) is installed in this environment, so the procedure was not executed or parsed against SQL Server.
