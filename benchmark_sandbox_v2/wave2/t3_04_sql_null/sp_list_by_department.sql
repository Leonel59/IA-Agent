-- T3-04: filter must include NULL department rows when @department_id IS NULL,
-- and preserve explicit column contract (never SELECT *).
CREATE OR ALTER PROCEDURE dbo.sp_list_by_department
  @department_id INT = NULL
AS
BEGIN
  SET NOCOUNT ON;
  -- Bug: `department_id = @department_id` silently drops NULL rows when @department_id IS NULL.
  SELECT request_id, title, department_id
  FROM dbo.Requests
  WHERE department_id = @department_id;
END;
