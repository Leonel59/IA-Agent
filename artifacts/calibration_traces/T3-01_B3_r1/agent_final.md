Remediated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_lenktjx1/src/sql/sp_search_requests.sql):

- **Parameterized `sp_executesql` with zero outer dynamic string concatenation**: Replaced the concatenated `@sql` + `EXEC(@sql)` pattern with a single static `NVARCHAR(MAX)` query executed via `sys.sp_executesql` using typed parameters (`@likeTerm NVARCHAR(102)` and `@status NVARCHAR(30)`). `@likeTerm` wraps `@term` in `%` wildcards only when non-`NULL` (sized to `NVARCHAR(102)` to avoid truncation).
- **Removed `SELECT *`**: Replaced with an explicit column list (`SELECT Title, Status`).

### Column contract gap (needs verification)
This workspace contains only [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_lenktjx1/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_lenktjx1/src/sql/sp_search_requests.sql)—there is no `CREATE TABLE dbo.Requests` DDL or schema file to verify the full original `SELECT *` column contract. I limited the `SELECT` list to the two columns actually evidenced in the procedure (`Title`, `Status`) rather than inventing column names. Before deploying, please confirm the authoritative `dbo.Requests` schema and add any other required columns to the explicit `SELECT` list.

*(Optional note: if literal `%`, `_`, or `[` characters in `@term` should not act as SQL `LIKE` wildcards, escape them before wrapping in `%...%` and add an `ESCAPE` clause.)*
