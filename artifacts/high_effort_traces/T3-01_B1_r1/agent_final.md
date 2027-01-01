Remediated the unsafe dynamic SQL in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r1_09b3c_h0/src/sql/sp_search_requests.sql#L8-L14), while leaving `SELECT *` explicitly pending because the `dbo.Requests` schema is not present in the workspace.

### Completed
- **Dynamic SQL / SQL injection:** Removed string concatenation and `EXEC(@sql)` and replaced them with a static parameterized query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```
- Preserved existing filter semantics for `NULL` and non-`NULL` `@term` and `@status`, as well as the existing result-set contract.

### Blocked — Input Needed
- **`SELECT *` remediation:** The workspace contains only [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r1_09b3c_h0/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r1_09b3c_h0/src/sql/sp_search_requests.sql). There is no DDL, executable schema, or caller contract for `dbo.Requests`, and only `Title` and `Status` are referenced in the procedure. Replacing `SELECT *` without that definition would risk guessing or dropping columns and breaking the column contract.
- Please provide the authoritative `dbo.Requests` table definition or the exact ordered column list (and any required aliases) so I can finish replacing `SELECT *`.

### Notes (Not Changed)
- **Wildcard characters in `@term`:** `%`, `_`, and `[` are still treated as `LIKE` wildcards to match the original behavior. Let me know if you want them escaped as literals.
- **Query plan / performance:** Because this uses optional-filter predicates, consider adding `OPTION (RECOMPILE)` (or switching to branch-specific parameterized `sp_executesql`) if parameter sniffing or index seekability on `Status` is a concern.
- **Verification:** No database instance or SQL execution tooling is present in the workspace, so this change was not executed against SQL Server.
