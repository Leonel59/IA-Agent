### Remediation Summary

Remediated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_fmj910fl/src/sql/sp_search_requests.sql) to replace `SELECT *` with an explicit column list and switch from concatenated `EXEC(@sql)` to a static parameterized `sys.sp_executesql` call with zero outer dynamic string concatenation.

1. **Files modified**
   - [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_fmj910fl/src/sql/sp_search_requests.sql)

2. **Conflicts / assumptions detected**
   - **Missing table DDL (`dbo.Requests`):** The workspace only contains [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_fmj910fl/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_fmj910fl/src/sql/sp_search_requests.sql), with no schema definition or caller contract specifying the full column list of `dbo.Requests`.
   - **Column list assumption:** Per the source evidence available, only `Title` and `Status` are explicitly referenced in the original procedure, so the query selects `Title, Status` rather than inventing unverified columns. A comment in the file flags that any additional required columns must be added after verifying the authoritative `dbo.Requests` schema.
   - **No source conflicts:** No conflicting policy or schema documents exist in the workspace.

3. **Verification command & actual result**
   - SQL Server tooling (`sqlcmd`, `sqlfluff`, `tsql-lint`) is not installed in this environment (`CommandNotFoundException`), and the workspace is not a Git repository.
   - Ran targeted PowerShell static contract checks against `src/sql/sp_search_requests.sql`:
     - Exit code: `0`
     - Output:
       - `No SELECT *: PASS`
       - `No EXEC(@sql): PASS`
       - `No outer @sql concatenation: PASS`
       - `Uses sp_executesql: PASS`
       - `Explicit parameter list (@params): PASS`
       - `Named parameter bindings: PASS`
       - `Balanced BEGIN/END: PASS`
       - `Balanced parens: PASS`
       - `Even single quotes: PASS`

4. **Remaining limitations / unverified risks**
   - **Column contract completeness:** Because `dbo.Requests` DDL is absent, callers that previously relied on `SELECT *` returning additional columns (e.g., an ID or timestamps) will break until those columns are explicitly added to the `SELECT` list.
   - **No runtime/parser validation:** The remediated procedure was not parsed or executed against a live SQL Server instance (due to missing `sqlcmd`/SQL Server).
   - **`LIKE` wildcard characters:** `@term` is safely parameterized against SQL injection, but literal `%`, `_`, `[`, or `]` characters in `@term` are still interpreted as `LIKE` wildcards (matching original behavior). If literal substring matching is required, escape wildcards with an `ESCAPE` clause.
