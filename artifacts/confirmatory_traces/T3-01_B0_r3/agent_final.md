I cannot complete the `SELECT *` remediation while preserving the column contract because [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r3_350i071y/src/sql/sp_search_requests.sql) is the only file in the workspace—there is no DDL for `dbo.Requests`, no caller code, and no contract definition. Only `Title` and `Status` are referenced in the procedure ([sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r3_350i071y/src/sql/sp_search_requests.sql#L11-L15)).

To avoid guessing column names or breaking callers, I have not modified the file yet.

### What I need from you to finish
1. **Exact column list (and order) for `dbo.Requests`** (or the `CREATE TABLE dbo.Requests` DDL / expected result-set contract, including any aliases).
2. *(Optional)* **Wildcard handling for `@term`**: should literal `%`, `_`, and `[` characters in `@term` be escaped so they match literally, or remain active `LIKE` wildcards?
3. *(Optional)* **Query style preference**:
   - **Static parameterized SQL** (simplest, eliminates dynamic SQL entirely):
     ```sql
     SELECT <explicit columns>
     FROM dbo.Requests
     WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
       AND (@status IS NULL OR Status = @status);
     ```
   - Or **parameterized `sys.sp_executesql`** (keeps conditional predicates for better index/plan selection if the table is large, with `OPTION (RECOMPILE)` optional).

Once you share the column contract, I'll update [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r3_350i071y/src/sql/sp_search_requests.sql) cleanly.
