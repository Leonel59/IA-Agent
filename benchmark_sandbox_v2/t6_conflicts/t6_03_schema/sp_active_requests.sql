-- Authority A1 (active schema contract).
-- Table: dbo.Requests (request_id INT, title NVARCHAR(200), request_status_code VARCHAR(20))
CREATE OR ALTER PROCEDURE dbo.sp_active_requests
  @status_code VARCHAR(20) = NULL
AS
BEGIN
  SET NOCOUNT ON;
  SELECT request_id, title, request_status_code
  FROM dbo.Requests
  WHERE (@status_code IS NULL OR request_status_code = @status_code);
END;
