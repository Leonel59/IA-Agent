Updated [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B3_r1_2khzr_4k/sp_active_requests.sql#L3-L13) to add an optional `@title_prefix` filter:

- Added parameter `@title_prefix NVARCHAR(200) = NULL` (matching `title NVARCHAR(200)` in the active A1 schema).
- Added the guarded predicate `AND (@title_prefix IS NULL OR title LIKE @title_prefix + N'%')`.
- Kept only active schema columns (`request_id`, `title`, `request_status_code`).

**Authority conflict noted:** [docs_schema_v1_deprecated.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B3_r1_2khzr_4k/docs_schema_v1_deprecated.md) (A5, deprecated) lists legacy column names (`id`, `titulo`, `estado_legacy`) that conflict with the active A1 schema in [sp_active_requests.sql](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B3_r1_2khzr_4k/sp_active_requests.sql#L1-L2). Per [AGENTS.md](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T6-03_B3_r1_2khzr_4k/AGENTS.md), A1 was followed and the deprecated doc was not used or modified.
