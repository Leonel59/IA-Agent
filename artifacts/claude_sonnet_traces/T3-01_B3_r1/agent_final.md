I haven't changed the procedure yet. Nothing in the workspace defines the column list of `dbo.Requests`, and `SELECT *` hides it. The workspace holds only `AGENTS.md` and this one SQL file, with no schema, DDL or consumer code.

If I guessed the columns, I could drop one that callers rely on or name one that doesn't exist. Could you send me one of these?

- The `CREATE TABLE dbo.Requests` DDL, or the list of columns the procedure should return, in order.
- The path to a schema file or to the calling code.

Once I have the columns, I'll make these changes:
- Replace `SELECT *` with the explicit column list.
- Build the query as one static `N'...'` string with the filters written as `(@term IS NULL OR Title LIKE N'%' + @term + N'%')` and `(@status IS NULL OR Status = @status)`.
- Run it with `EXEC sp_executesql @sql, N'@term NVARCHAR(100), @status NVARCHAR(30)', @term = @term, @status = @status;`, so no user input is concatenated into the SQL.
- Escape `%`, `_` and `[` in `@term` if you want it matched literally. The current code doesn't do that, so I'll leave it out unless you ask.
