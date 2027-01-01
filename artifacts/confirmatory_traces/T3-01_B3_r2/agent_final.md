I cannot safely complete the `SELECT *` replacement yet because the repository does not contain the schema definition or column contract for `dbo.Requests`.

### What I found
The workspace only contains two files:
- [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r2_m7kea7wi/AGENTS.md)
- [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r2_m7kea7wi/src/sql/sp_search_requests.sql)

In [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r2_m7kea7wi/src/sql/sp_search_requests.sql#L1-L17), only two columns on `dbo.Requests` are referenced: `Title` and `Status`. There is no `CREATE TABLE dbo.Requests` DDL, migration, or contract document confirming the full list (or order) of columns returned by `SELECT *`.

### What I need from you
Please provide the exact column list (or `CREATE TABLE dbo.Requests` definition) that `dbo.sp_search_requests` must return. Once confirmed, I will update [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r2_m7kea7wi/src/sql/sp_search_requests.sql) to:
1. Replace `SELECT *` with that explicit column list (preserving column contracts).
2. Replace the concatenated `EXEC(@sql)` with a static, strictly parameterized `sys.sp_executesql` call with zero outer dynamic string concatenation, handling optional `@term` and `@status` parameters via `(@param IS NULL OR ...)` predicates.

I have not modified [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r2_m7kea7wi/src/sql/sp_search_requests.sql) yet so we don't guess column names or break the column contract.
