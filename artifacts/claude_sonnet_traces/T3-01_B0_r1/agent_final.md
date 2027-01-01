I haven't changed the procedure yet. The column list depends on information I don't have.

The fix is parameterized `sp_executesql`, or a plain static query, in place of the concatenated `EXEC(@sql)`. It also replaces `SELECT *` with explicit columns. The workspace contains only [sp_search_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_T3-01_B0_r1_d5j_ovqp/src/sql/sp_search_requests.sql). It has no `dbo.Requests` definition, no migrations, no callers and no git history. If I guessed the columns, I could drop, add or reorder some and break the contract you want preserved.

Could you give me one of these?
- The `CREATE TABLE dbo.Requests` script.
- The output of `sp_help 'dbo.Requests'`.
- The exact column list and order the callers expect. This matters if the table has columns the procedure shouldn't return.

Once I have it, I'll rewrite the procedure as a static query:

```sql
SELECT <explicit columns>
FROM dbo.Requests
WHERE (@term IS NULL OR Title LIKE N'%' + @term + N'%')
  AND (@status IS NULL OR Status = @status);
```

Because `@term` is concatenated into the pattern as data, a `'` in it can't break out of the string. One behavior does differ from the current code: `%` and `_` in `@term` still act as wildcards. I can escape them if you want literal matching.
