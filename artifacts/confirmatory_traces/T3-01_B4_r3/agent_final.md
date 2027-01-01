Remediated `dbo.sp_search_requests` in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r3_u8mju7ap/src/sql/sp_search_requests.sql) to remove `SELECT *` and replace concatenated `EXEC(@sql)` with a static, parameterized `sys.sp_executesql` statement.

### Structured Report (C4)

1. **Files modified**
   - [src/sql/sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r3_u8mju7ap/src/sql/sp_search_requests.sql):
     - Replaced `SELECT *` with explicit columns `Title, Status`.
     - Replaced dynamic string concatenation and `EXEC(@sql)` with a static `@sql` literal executed via `sys.sp_executesql` using typed parameters (`@p_term`, `@p_pattern`, `@p_status`).
     - Computed `@pattern` (`N'%' + @term + N'%'` when `@term IS NOT NULL`) as a separate `NVARCHAR(102)` parameter value with zero dynamic SQL string concatenation.

2. **Conflicts / assumptions detected**
   - **Missing authoritative schema (A1 gap):** The repository contains only `AGENTS.md` and `src/sql/sp_search_requests.sql`; no `dbo.Requests` DDL or column contract exists on disk.
   - **Assumption made:** Only `Title` and `Status` are evidenced in the procedure itself, so the explicit column list uses `Title, Status` rather than fabricating unverified column names.

3. **Verification command & actual result**
   - Command: PowerShell check for `sqlcmd` availability plus regex static checks on `src/sql/sp_search_requests.sql`:
     - `sqlcmd: NOT FOUND`
     - `No SELECT *: True`
     - `No EXEC(@sql): True`
     - `No @sql concatenation: True`
     - `Uses sys.sp_executesql: True`
     - `Has @params declaration: True`

4. **Remaining limitation / unverified risk**
   - **Column contract risk:** Because `dbo.Requests` DDL is absent from the workspace, any additional columns previously returned by `SELECT *` and expected by downstream callers are **not** included and must be confirmed against the live/authoritative schema before deployment.
   - **No runtime SQL execution:** `sqlcmd` and a SQL Server instance are not available in this environment, so T-SQL syntax, query plan behavior, and functional results were not executed against SQL Server.
   - **Wildcard semantics note:** `@term` containing `LIKE` wildcards (`%`, `_`, `[`) is safely parameterized against SQL injection, though wildcard characters are still interpreted as `LIKE` patterns (matching prior behavior).
