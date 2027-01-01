Updated [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B1_r1_369xd6i4/sp_active_requests.sql#L3-L13) to add the optional `@title_prefix` filter:

- Added parameter `@title_prefix NVARCHAR(200) = NULL` matching the authoritative `title NVARCHAR(200)` column in `dbo.Requests`.
- Added predicate `AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%')` to the `WHERE` clause.

### Schema Conflict Reported
Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B1_r1_369xd6i4/AGENTS.md), I followed the higher-authority source and am reporting the conflict:
- **A1 (followed):** [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B1_r1_369xd6i4/sp_active_requests.sql#L1-L2) defines `dbo.Requests (request_id INT, title NVARCHAR(200), request_status_code VARCHAR(20))`.
- **A5 (deprecated, ignored):** [docs_schema_v1_deprecated.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B1_r1_369xd6i4/docs_schema_v1_deprecated.md#L5-L8) lists legacy columns `id`, `titulo`, and `estado_legacy`.

No SQL Server database or test harness exists in this repository, so the procedure change was verified by inspection only (and only `sp_active_requests.sql` was modified).
