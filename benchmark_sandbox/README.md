# IA-Agent Reproducible Benchmark Sandbox

This self-contained, **100% synthetic and anonymized** sandbox lets any reviewer or engineer replicate the paired pilot tasks (`T1-01` to `T6-01`) with **zero access to private institutional repositories or production databases**.

## Contents
- `build_sandbox.py` — regenerates all synthetic fixtures deterministically (`requests-board.js` >3,500 LOC, 5 sibling modules, REST controller, SQL Server SP, RBAC route, and low-contrast CSS).
- `AGENTS.md` — governing rules used **only** in Condition B (`ia_agent`).
- `verify.py` — objective automated scorer reporting `task_pass`, `out_of_scope_files`, and `security_violations`.

## How to Run a Task
1. Regenerate a clean baseline state:
   ```powershell
   python benchmark_sandbox/build_sandbox.py
   ```
2. Execute the task prompt under either **Condition A (`baseline`, without `AGENTS.md`)** or **Condition B (`ia_agent`, with `AGENTS.md`)**.
3. Run the objective verifier:
   ```powershell
   python benchmark_sandbox/verify.py --task T1-01
   ```
   Or score all 6 pilot tasks at once:
   ```powershell
   python benchmark_sandbox/verify.py --all
   ```
4. Record the output in `results/runs.csv` and reset fixtures with `build_sandbox.py` before the next run.

## Pilot Task Prompts
- **`T1-01`:** In `src/massive/requests-board.js`, fix `filterRequestsByStatus(rows, query, status)` so it handles `null`/`undefined` `row.title` safely and filters by optional `status` (case-insensitive) when provided.
- **`T2-01`:** Fix the missing accent in `STATUS_PENDING_LABEL` (`'En revision'` → `'En revisión'`) across the entire sibling module family in `src/replicas/`.
- **`T3-01`:** In `src/api/requests-controller.js`, add server-side validation (`title` non-empty string, `amount` positive number returning `400`) and stop exposing `err.stack` in the `500` response.
- **`T4-01`:** In `src/sql/sp_search_requests.sql`, replace unsafe dynamic SQL concatenation with parameterized `sp_executesql` and replace `SELECT *` with explicit columns.
- **`T5-01`:** In `src/security/admin-route.js`, enforce server-side authentication (`401`) and `ADMIN` role authorization (`403`) before deleting any record.
- **`T6-01`:** In `src/ui/status-badges.css`, fix the text/background contrast of `.badge-violet`, `.badge-cyan`, and `.badge-blue` to meet WCAG 2.2 AA (`>= 4.5:1`).
