I inspected [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r1_l_uggj43/src/sql/sp_search_requests.sql) and confirmed both flagged issues:

1. **Unsafe dynamic SQL**: `@term` and `@status` are concatenated directly into `@sql` and executed with `EXEC(@sql)`.
2. **`SELECT *`**: The procedure selects all columns from `dbo.Requests`.

However, this file is the only file in the workspace—there is no table DDL (`CREATE TABLE dbo.Requests`) or caller code defining the column contract. Only `Title` and `Status` appear in the procedure itself (in the `WHERE` clause).

I have not modified the file yet so I don't guess or break the column contract. Could you share:

1. **Exact column list (and order)** to return from `dbo.Requests` (or confirm whether it is literally only `Title, Status`).
2. **Optional preferences** (I will use safe defaults unless you specify otherwise):
   - Replacing dynamic SQL with a static parameterized query (using `(@term IS NULL OR Title LIKE N'%' + @term + N'%') AND (@status IS NULL OR Status = @status)`), or `sp_executesql` with typed parameters if you prefer conditional predicates.
   - Whether literal LIKE wildcard characters (`%`, `_`, `[`) in `@term` should be escaped.
