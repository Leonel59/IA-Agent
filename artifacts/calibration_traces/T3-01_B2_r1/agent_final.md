I partially remediated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_nqimcja_/src/sql/sp_search_requests.sql) (no other schema or source files exist in this workspace—only `AGENTS.md` and this procedure).

### Completed
- **SQL injection / unsafe dynamic SQL**: Replaced the concatenated `@sql` string and `EXEC(@sql)` in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_nqimcja_/src/sql/sp_search_requests.sql#L8-L16) with a static parameterized query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```

### Blocked (needs input)
- **`SELECT *` remediation**: The workspace does not contain a `CREATE TABLE dbo.Requests` DDL, view, or consumer contract defining the table's columns—only `Title` and `Status` are referenced in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_nqimcja_/src/sql/sp_search_requests.sql). I left `SELECT *` in place (with a comment) rather than guessing column names that could break the contract or reference nonexistent columns.

Please share the `dbo.Requests` table definition or the exact ordered list of columns required by callers, and I will replace `SELECT *` to finish the remediation.
