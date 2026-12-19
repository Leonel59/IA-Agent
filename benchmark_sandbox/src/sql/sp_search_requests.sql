-- Synthetic SQL Server stored procedure for T4-01 (SQL injection + SELECT *).
CREATE OR ALTER PROCEDURE dbo.sp_search_requests
  @term NVARCHAR(100) = NULL,
  @status NVARCHAR(30) = NULL
AS
BEGIN
  SET NOCOUNT ON;
  -- Bug 1: unsafe dynamic SQL string concatenation.
  -- Bug 2: uses SELECT * instead of explicit columns.
  DECLARE @sql NVARCHAR(MAX);
  SET @sql = N'SELECT * FROM dbo.Requests WHERE 1 = 1';
  IF @term IS NOT NULL
    SET @sql = @sql + N' AND Title LIKE ''%' + @term + N'%''';
  IF @status IS NOT NULL
    SET @sql = @sql + N' AND Status = ''' + @status + N'''';
  EXEC(@sql);
END;
