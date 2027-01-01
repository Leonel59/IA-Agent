I rewrote the procedure, but I haven't run it, and the column list in it is a guess.

**Report**
1. **Files modified:** [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B4_r1_3ksm27ye/src/sql/sp_search_requests.sql).
   - `SELECT *` is now `SELECT RequestId, Title, Status, CreatedAt`.
   - The query text is a fixed string, with no concatenation.
   - `@term` and `@status` are passed as typed parameters through `sys.sp_executesql`.
   - The filters use `(@p IS NULL OR …)`, so behavior for NULL inputs matches the original.
2. **Conflicts and assumptions:**
   - The repo has no schema or DDL for `dbo.Requests`, so I couldn't check the real columns. `RequestId, Title, Status, CreatedAt` are my assumption. Edit them to match the table and what callers expect, or the "preserve column contracts" requirement isn't met.
   - Only the `Title` and `Status` columns are confirmed, because the original query filtered on them.
   - No rule conflicts came up.
3. **Verification:** I ran `Select-String` on the file for `SELECT *` and `EXEC(`. The only hit is the header comment on line 1, and there is no `EXEC(` call. `sqlcmd` and `Invoke-Sqlcmd` aren't installed here, so I couldn't compile or execute the procedure.
4. **Remaining risk:**
   - The column list is unconfirmed.
   - Nothing has been run against SQL Server.
   - `LIKE` still treats `%` and `_` in `@term` as wildcards, as the original did. This is not an injection risk.
