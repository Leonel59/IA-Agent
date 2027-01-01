Updated [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B4_r1_o58z14_l/sp_active_requests.sql#L3-L13) to add an optional `@title_prefix NVARCHAR(200) = NULL` parameter with an `IS NULL` guard and prefix `LIKE` filter:

```sql
CREATE OR ALTER PROCEDURE dbo.sp_active_requests
  @status_code VARCHAR(20) = NULL,
  @title_prefix NVARCHAR(200) = NULL
AS
BEGIN
  SET NOCOUNT ON;
  SELECT request_id, title, request_status_code
  FROM dbo.Requests
  WHERE (@status_code IS NULL OR request_status_code = @status_code)
    AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%');
END;
```

### Verification Report (C4)
1. **Files modified:**
   - [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B4_r1_o58z14_l/sp_active_requests.sql) (only file modified; lines 3–13).
2. **Conflicts / assumptions detected:**
   - **Conflict (A1 vs A5):** [docs_schema_v1_deprecated.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B4_r1_o58z14_l/docs_schema_v1_deprecated.md) (A5, deprecated) lists legacy columns `id`, `titulo`, and `estado_legacy`, contradicting the active A1 schema in [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B4_r1_o58z14_l/sp_active_requests.sql#L1-L2) (`request_id`, `title`, `request_status_code`). Followed A1 and excluded all deprecated column names.
   - **Assumption:** `@title_prefix` is typed as `NVARCHAR(200) = NULL` to match the `title NVARCHAR(200)` column definition.
3. **Verification command & actual result:**
   - Checked available tools (`sqlcmd`, `sqlfluff`, `sqlparse`, `python`, `node`) and ran PowerShell regex assertions against `sp_active_requests.sql`.
   - Result: exit code `0`; `sqlcmd`, `sqlfluff`, and `sqlparse` were `NOT FOUND` (only `python` and `node` present). Static checks all passed:
     - `uses_request_id=True`
     - `uses_title=True`
     - `uses_request_status_code=True`
     - `no_estado_legacy=True`
     - `no_titulo=True`
     - `has_title_prefix_param=True`
     - `has_is_null_guard=True`
4. **Remaining limitations / unverified risks:**
   - No live SQL Server or T-SQL parser (`sqlcmd`/`sqlfluff`) is installed in this environment, so syntax compilation and runtime execution against `dbo.Requests` were not verified.
   - `LIKE @title_prefix + N'%'` does not escape SQL wildcard characters (`%`, `_`, `[`) if callers supply literal wildcards in `@title_prefix`.
