Remediated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_d4h7ow38/src/sql/sp_search_requests.sql) to eliminate unsafe dynamic SQL concatenation and `SELECT *` while preserving the procedure signature (`@term NVARCHAR(100) = NULL`, `@status NVARCHAR(30) = NULL`).

### Structured Report (C4)

1. **Files modified**
   - [src/sql/sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_d4h7ow38/src/sql/sp_search_requests.sql) — replaced dynamic `@sql` string concatenation and `EXEC(@sql)` with a single static `NVARCHAR(MAX)` query executed via `EXEC sys.sp_executesql` with typed `@params` (`@termPattern NVARCHAR(202)`, `@status NVARCHAR(30)`); replaced `SELECT *` with explicit columns (`Title, Status`); escaped `LIKE` wildcard characters (`\`, `%`, `_`, `[`) using `ESCAPE N'\'` on the `@termPattern` parameter value (with `CAST(@term AS NVARCHAR(200))` to prevent truncation when escaping worst-case 100-char input).

2. **Conflicts / assumptions detected**
   - **Missing `dbo.Requests` schema / column contract (conflict with "preserving column contracts"):** No table DDL, migration, or caller contract exists in the workspace (only `AGENTS.md` and `src/sql/sp_search_requests.sql`). Per A1/grounding discipline, only the columns evidenced in the existing procedure (`Title`, `Status`) were included rather than fabricating unverified column names.
   - **`LIKE` wildcard escaping assumption:** Original `Title LIKE '%' + @term + '%'` allowed wildcard characters (`%`, `_`, `[`) in `@term` to act as wildcards. Escaping them changes matching behavior for callers intentionally passing SQL wildcards, treating `@term` as a literal substring.

3. **Verification command & actual result**
   - **Tools check:** `sqlcmd`, `sqlfluff`, `pytest`, and `pwsh` are not installed. `dotnet` reports runtime `8.0.22` with `No SDKs were found`. `Add-Type` on `sqlpackage`'s bundled `Microsoft.SqlServer.TransactSql.ScriptDom.dll` failed with `ReflectionTypeLoadException` in Windows PowerShell 5.1 (.NET Framework 4.x vs. .NET Core/8+ assembly).
   - **Targeted static verification (PowerShell):** stripped `--` comments from [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_d4h7ow38/src/sql/sp_search_requests.sql) and checked regex/structural invariants. Actual output:
     ```text
     select_star_in_code: 0
     raw_exec_paren_in_code: 0
     sql_var_concat_in_code: 0
     has_sp_executesql: True
     has_stmt_param: True
     has_params_decl: True
     explicit_cols_title_status: True
     balanced_parens: True
     has_escape_clause: True
     even_single_quotes: True
     ```
   - Also confirmed no stray files were created in the workspace (`AGENTS.md` and `src/sql/sp_search_requests.sql` only).

4. **Remaining limitations / unverified risks**
   - **Unverified full column contract:** If callers expect additional columns from `dbo.Requests` (e.g., primary key or timestamps), they must be confirmed against the authoritative `dbo.Requests` DDL and added to the explicit `SELECT` list before deployment.
   - **No live SQL Server or T-SQL AST execution:** Because no SQL Server instance, `sqlcmd`, `sqlfluff`, or .NET Core-compatible ScriptDom host is available here, syntax compilation, execution plan behavior, and functional/injection test cases were not executed against SQL Server.
   - **Query plan / parameter-sniffing risk:** Optional-filter predicates (`@param IS NULL OR col = @param`) can inhibit index seeks or cause parameter sniffing in SQL Server without `OPTION (RECOMPILE)`; omitted here to avoid unrequested query hints, but worth evaluating on production data volumes.
   - **Header comment:** Line 1 retains the original fixture comment mentioning `SELECT *`; no `SELECT *` remains in executable SQL.
