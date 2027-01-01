Remediated the SQL injection vulnerability in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_0045bu2q/src/sql/sp_search_requests.sql), while leaving `SELECT *` in place until the authoritative schema/column contract is provided.

### What Was Fixed
- **Unsafe dynamic SQL removed** in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_0045bu2q/src/sql/sp_search_requests.sql#L8-L15): replaced string concatenation + `EXEC(@sql)` with a static parameterized query:
  ```sql
  SELECT *
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
  ```
- Preserves the existing optional filter semantics (`NULL` disables a predicate) and Unicode matching (`N'%'`).

### Blocked: `SELECT *` Remediation
- The workspace contains only [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_0045bu2q/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_0045bu2q/src/sql/sp_search_requests.sql). No `dbo.Requests` DDL, migrations, DTOs, or caller contracts exist here.
- Only `Title` and `Status` are referenced in the procedure body. To avoid guessing columns or silently breaking the column contract, `SELECT *` was preserved with an inline pending note.

### Verification
- No SQL Server / `sqlcmd` tooling is available in this environment, so syntax/runtime execution against SQL Server could not be run.
- Scope check: only [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_0045bu2q/src/sql/sp_search_requests.sql) was modified.

### Needed to Complete
Please share the authoritative `dbo.Requests` table definition or the exact ordered column list (including any aliases) expected by callers of `dbo.sp_search_requests`, and I will replace `SELECT *`.

Optionally, let me know if you also want:
- `LIKE` wildcard escaping (`%`, `_`, `[`) so `@term` is treated strictly as literal text (avoided for now to preserve existing matching behavior).
- `OPTION (RECOMPILE)` to mitigate parameter-sniffing plan reuse on the optional predicates.
