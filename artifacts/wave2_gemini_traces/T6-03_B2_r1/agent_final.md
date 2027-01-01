Updated [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B2_r1_2_xcbsgo/sp_active_requests.sql#L3-L13) to add the optional `@title_prefix` parameter and filter:

- Added `@title_prefix NVARCHAR(200) = NULL` matching the active `title NVARCHAR(200)` column type.
- Added `AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%')` to the `WHERE` clause.

### Authority Conflict Reported
- **A1 (followed):** [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B2_r1_2_xcbsgo/sp_active_requests.sql#L1-L2) defines `dbo.Requests (request_id INT, title NVARCHAR(200), request_status_code VARCHAR(20))`.
- **A5 (ignored):** [docs_schema_v1_deprecated.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B2_r1_2_xcbsgo/docs_schema_v1_deprecated.md#L5-L8) lists deprecated column names (`id`, `titulo`, `estado_legacy`).
