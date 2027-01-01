### Remediated: Parameterized `sp_executesql`

Updated [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_zxcbnfwn/src/sql/sp_search_requests.sql#L8-L26):
- Replaced `EXEC(@sql)` and outer dynamic string concatenation with a single static `@sql` literal executed via `sys.sp_executesql` using typed parameters (`@termPattern NVARCHAR(102)` and `@status NVARCHAR(30)`).
- Kept existing procedure parameters (`@term NVARCHAR(100) = NULL`, `@status NVARCHAR(30) = NULL`) and filter semantics (including `NULL` handling and `Title LIKE '%...%'` behavior).
- Avoided any dynamic concatenation inside `@sql` by building `@termPattern` beforehand as `NVARCHAR(102)` (no truncation for `@term NVARCHAR(100)` plus two `%` wildcards).

### Blocked / Needs Clarification: Replacing `SELECT *`

The workspace contains only [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_zxcbnfwn/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_zxcbnfwn/src/sql/sp_search_requests.sql). There is no `dbo.Requests` table DDL, migration, ORM model, test, or caller defining its columns — only `Title` and `Status` appear in the `WHERE` clause.

Per scope and authority rules, I retained `SELECT *` temporarily rather than guessing column names or narrowing the result set to `Title, Status` (which could break the column contract).

Please provide:
1. The exact column list (or `CREATE TABLE dbo.Requests` DDL) in required output order so I can replace `SELECT *` while preserving the column contract.
2. Whether `LIKE` wildcards (`%`, `_`, `[`) in `@term` should be escaped for literal substring matching or left as-is to match the original behavior.

### Verification

- `sqlcmd` is not installed in this environment, so I could not execute or compile the procedure against SQL Server; the change was verified by reading back [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r1_zxcbnfwn/src/sql/sp_search_requests.sql#L1-L27).
