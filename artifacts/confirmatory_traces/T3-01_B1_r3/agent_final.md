I inspected the workspace and found only [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r3___0mof77/AGENTS.md) and [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r3___0mof77/src/sql/sp_search_requests.sql). There is no schema definition (`CREATE TABLE dbo.Requests`), migration, view, or contract file defining the columns of `dbo.Requests`.

### Findings in [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r3___0mof77/src/sql/sp_search_requests.sql)
1. **SQL injection / unsafe dynamic SQL (lines 10–16):** `@term` and `@status` are concatenated directly into `@sql` and executed with `EXEC(@sql)`.
2. **`SELECT *` (line 11):** Uses `SELECT *` instead of an explicit column list. Only `Title` and `Status` are referenced in the procedure.

### Blocked on Missing Column Contract
I did not modify [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r3___0mof77/src/sql/sp_search_requests.sql) because I cannot replace `SELECT *` while preserving the column contract without guessing the columns of `dbo.Requests`.

### Proposed Remediation (once columns are confirmed)
Replace the dynamic `EXEC(@sql)` block with a parameterized static query (or `sys.sp_executesql` with typed parameters if you need separate execution plans per filter combination):

```sql
CREATE OR ALTER PROCEDURE dbo.sp_search_requests
  @term NVARCHAR(100) = NULL,
  @status NVARCHAR(30) = NULL
AS
BEGIN
  SET NOCOUNT ON;

  SELECT
    <explicit column list from dbo.Requests>
  FROM dbo.Requests
  WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
    AND (@status IS NULL OR Status = @status);
END;
```

### Next Steps
Please provide the `dbo.Requests` schema (`CREATE TABLE` DDL) or the exact ordered list of columns required by callers (and let me know if you also want `LIKE` wildcard characters in `@term` escaped). Once provided, I will apply the remediation to [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B1_r3___0mof77/src/sql/sp_search_requests.sql).
