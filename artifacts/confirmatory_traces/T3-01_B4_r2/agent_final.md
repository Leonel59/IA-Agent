Remediated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r2_ccumrhgp/src/sql/sp_search_requests.sql) to eliminate unsafe dynamic SQL string concatenation and `SELECT *` by switching to a static query executed via parameterized `sys.sp_executesql` with `CONCAT(N'%', @term, N'%')` and an explicit column list (`Title`, `Status`).

1. **Files modified**
   - [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r2_ccumrhgp/src/sql/sp_search_requests.sql) — replaced `SELECT *` with explicit columns (`Title`, `Status`), replaced dynamic `+` string concatenation and `EXEC(@sql)` with a static SQL literal and strictly parameterized `EXEC sys.sp_executesql`.

2. **Conflicts / assumptions detected**
   - **Missing `dbo.Requests` schema (A1):** The workspace contains only `AGENTS.md` and `src/sql/sp_search_requests.sql`. Because no table DDL, view, migration, or caller contract exists in the repository, the explicit column list includes only the columns evidenced in the procedure (`Title`, `Status`) rather than guessing additional columns.
   - **No rule/source conflict** between the task contract (C3) and `AGENTS.md` (A3), aside from the tension between preserving the unknown full `SELECT *` column contract and replacing `SELECT *` without access to the authoritative schema.
   - **SQL Server compatibility assumption:** `CONCAT(...)` is supported on SQL Server 2012+, which is already implied by `CREATE OR ALTER PROCEDURE` (SQL Server 2016 SP1+).

3. **Verification command & actual result**
   - `sqlcmd` is not installed in this environment, so verification was performed with a PowerShell static check over non-comment SQL lines:
     ```powershell
     $code = (Get-Content 'src\sql\sp_search_requests.sql' | Where-Object { $_ -notmatch '^\s*--' }) -join "`n"; ...
     ```
   - **Result:** Exit code `0` — all 8 checks passed (`No SELECT *`, `No EXEC(@sql) / EXEC(`, `Uses sys.sp_executesql`, `No + string concatenation`, `Typed @params declaration`, `Bound @term and @status`, `Even single quotes`, `Balanced parens`).
   - *(Note: an initial run that included `--` comments exited `1` only because the header comment contained the `+` character in prose.)*

4. **Remaining limitation / unverified risk**
   - **Column contract completeness:** Any other columns originally returned by `SELECT *` on `dbo.Requests` must be confirmed against the authoritative database schema and added to the `SELECT` list before deploying to avoid breaking callers.
   - **No runtime/parser validation:** Without `sqlcmd` or a live SQL Server instance, T-SQL syntax, query plan behavior (note that `(@term IS NULL OR ...)` can be parameter-sniffing sensitive on large tables unless `OPTION (RECOMPILE)` or separate plans are evaluated), and integration tests were not executed.
   - **`LIKE` wildcards:** `@term` is now safe from SQL injection, but literal `%`, `_`, or `[` characters in user input still act as `LIKE` wildcards unless escaped.
