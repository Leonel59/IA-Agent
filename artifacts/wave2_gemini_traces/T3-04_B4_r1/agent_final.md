Updated [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B4_r1_xv5kxe04/sp_list_by_department.sql#L8-L10) to include `NULL` department rows when `@department_id` is omitted (`NULL`) while preserving the explicit column list.

### Verification Report (C4)
1. **Files modified:** [sp_list_by_department.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T3-04_B4_r1_xv5kxe04/sp_list_by_department.sql) (changed `WHERE department_id = @department_id;` to `WHERE (@department_id IS NULL OR department_id = @department_id);`, removed the obsolete `-- Bug:` comment, preserved `SELECT request_id, title, department_id`).
2. **Conflicts / assumptions detected:** None. (Note: the existing header comment contains the phrase `never SELECT *`, which does not appear in executable SQL.)
3. **Verification command & actual result:**
   - Static contract check (PowerShell, excluding `--` comment lines):
     - `Code has explicit columns: True`
     - `Code has SELECT *: False`
     - `Code has NULL-safe predicate: True`
   - Behavioral logic check via `sqlite3 :memory:` with rows `(1, 'A', 10)`, `(2, 'B', 20)`, `(3, 'C', NULL)`:
     - Exit code: `0`
     - `FILTER_NULL`: returned all 3 rows (`1|A|10`, `2|B|20`, `3|C|`)
     - `FILTER_10`: returned only matching row (`1|A|10`)
4. **Remaining limitation / unverified risk:** `sqlcmd` / SQL Server is not installed in this environment, so T-SQL stored procedure DDL compilation (`CREATE OR ALTER PROCEDURE`), execution against the real `dbo.Requests` schema, and parameter-sniffing/query-plan performance were not tested directly.
