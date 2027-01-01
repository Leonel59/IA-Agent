I fixed the injection in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B2_r1_2dh3m_pe/src/sql/sp_search_requests.sql), but the column list is still a guess. I haven't run the procedure.

- **Injection:** The string-built `EXEC(@sql)` is now a static query that uses `@term` and `@status` as parameters. I also escape the `LIKE` wildcards `%`, `_` and `[` in `@term`, so the search term is matched literally. The filters still behave as before: a `NULL` parameter means no filter on that field.
- **`SELECT *`:** It is now `SELECT Id, Title, Status`. The repo has no `dbo.Requests` schema, so I had to guess those columns. You didn't answer my question about the column list.
- **What you need to do:** Replace that list with the real columns, in the order `SELECT *` returned them. I left a `TODO(verify)` comment at that line. If you send me the table definition, I'll finish it.
