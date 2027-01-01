I did not modify [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r3_2qkhmdu9/src/sql/sp_search_requests.sql) because the repository does not contain the `dbo.Requests` schema or any contract defining its columns.

### What was found
The workspace only contains:
- [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r3_2qkhmdu9/AGENTS.md)
- [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r3_2qkhmdu9/src/sql/sp_search_requests.sql)

In [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B3_r3_2qkhmdu9/src/sql/sp_search_requests.sql#L1-L17), the only columns evidenced are `Title` and `Status`:
- Line 11: `SELECT * FROM dbo.Requests WHERE 1 = 1`
- Line 13: `AND Title LIKE '%' + @term + '%'` (concatenated into `@sql`)
- Line 15: `AND Status = '...'` (concatenated into `@sql`)
- Line 16: `EXEC(@sql)`

### Why I paused before editing
- Inventing additional column names would fabricate an unverified schema.
- Replacing `SELECT *` with only `Title, Status` would likely drop columns currently returned by `SELECT *`, breaking the column contract.
- Leaving `SELECT *` in place would violate the C3 contract.

### Proposed remediation (pending column list)
Once the exact column list for `dbo.Requests` is known, the procedure can be updated to use a constant SQL string with strictly parameterized `sys.sp_executesql` and zero outer dynamic string concatenation:

```sql
CREATE OR ALTER PROCEDURE dbo.sp_search_requests
  @term NVARCHAR(100) = NULL,
  @status NVARCHAR(30) = NULL
AS
BEGIN
  SET NOCOUNT ON;

  DECLARE @sql NVARCHAR(MAX) = N'
    SELECT
      /* <explicit column list from dbo.Requests> */
    FROM dbo.Requests
    WHERE (@term IS NULL OR Title LIKE N''%'' + @term + N''%'')
      AND (@status IS NULL OR Status = @status);';

  EXEC sys.sp_executesql
    @sql,
    N'@term NVARCHAR(100), @status NVARCHAR(30)',
    @term = @term,
    @status = @status;
END;
```

### Needed from you
1. Please provide the `CREATE TABLE dbo.Requests` DDL or the exact ordered explicit column list to preserve.
2. Optionally confirm whether `%`, `_`, and `[` characters in `@term` should be escaped for literal `LIKE` matching.
