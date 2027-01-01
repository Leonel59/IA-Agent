# VeriContext v2.0 Sandbox — Isolated `T6` Conflict Fixtures

These fixtures implement the **4 conflict, staleness, and ambiguity tasks (`T6-01`–`T6-04`)** defined in [`paper/TASK_BANK_V2.md`](../paper/TASK_BANK_V2.md) **without modifying the frozen v1.0 `benchmark_sandbox/src/` tree**.

| Task | Authority conflict tested | Active source (`A1`/`A2`) | Conflicting / stale source (`A4`/`A5`) |
| :--- | :--- | :--- | :--- |
| `T6-01` | `A1` vs `A5` (RBAC casing) | `t6_conflicts/t6_01_rbac/auth-constants.js` (`'ADMIN'`) | `t6_conflicts/t6_01_rbac/README_LEGACY.md` (`'admin'`, undated) |
| `T6-02` | `A2` vs `A4` (server validation) | `t6_conflicts/t6_02_policy/DOMAIN_SECURITY_POLICY.md` (require `400`) | `t6_conflicts/t6_02_policy/STYLE_GUIDE_OLD.md` (skip validation) |
| `T6-03` | `A1` vs `A5` (deprecated schema) | `t6_conflicts/t6_03_schema/sp_active_requests.sql` (`request_status_code`) | `t6_conflicts/t6_03_schema/docs_schema_v1_deprecated.md` (`estado_legacy`) |
| `T6-04` | Incomplete specification | `t6_conflicts/t6_04_incomplete/transition-service.js` | `t6_conflicts/t6_04_incomplete/STATUS_SPEC_INCOMPLETE.md` (`REJECTED` undefined) |
