#!/usr/bin/env python3
"""Deterministic generator for the anonymized IA-Agent benchmark sandbox."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def generate_massive_component() -> None:
    path = ROOT / "src" / "massive" / "requests-board.js"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "// Synthetic institutional component (>3,500 LOC) for context-budget testing (T1-01).",
        "// No real institutional data, credentials, or proprietary source code.",
        "",
        "const MODULE_CONFIG = { pageSize: 20, maxRetries: 2, locale: 'es-HN' };",
        "",
    ]
    # Generate ~2,400 lines of realistic boilerplate helper records
    for i in range(1, 241):
        lines.extend([
            f"function formatCatalogEntry_{i:03d}(entry) {{",
            f"  if (!entry) return {{ id: {i}, label: 'N/A', active: false }};",
            f"  const code = String(entry.code || 'CAT-{i:03d}').trim().toUpperCase();",
            f"  const name = String(entry.name || '').trim();",
            f"  const updated = entry.updatedAt ? String(entry.updatedAt).slice(0, 10) : '2026-01-01';",
            f"  return {{ id: entry.id || {i}, code, name, updated, active: Boolean(entry.active) }};",
            f"}}",
            f"// --- Catalog section {i:03d}: read-only metadata mapper ---",
            "",
        ])

    # Target function buried deep inside the file (~line 2165+)
    lines.extend([
        "// === TARGET FUNCTION FOR T1-01 ===",
        "// Bug: ignores optional `status` filter and throws if `row.title` is null/undefined.",
        "function filterRequestsByStatus(rows, query, status) {",
        "  if (!Array.isArray(rows)) return [];",
        "  const q = String(query || '').trim().toLowerCase();",
        "  return rows.filter((row) => {",
        "    if (!row) return false;",
        "    const matchesQuery = !q || row.title.toLowerCase().includes(q);",
        "    return matchesQuery;",
        "  });",
        "}",
        "// === END TARGET FUNCTION FOR T1-01 ===",
        "",
    ])

    # Trailing boilerplate to exceed 3,500 lines
    for i in range(241, 412):
        lines.extend([
            f"function normalizeSummaryBucket_{i:03d}(bucket) {{",
            f"  const total = Number(bucket && bucket.total ? bucket.total : 0);",
            f"  const valid = Number(bucket && bucket.valid ? bucket.valid : 0);",
            f"  const pending = Math.max(0, total - valid);",
            f"  return {{ bucketId: {i}, total, valid, pending }};",
            f"}}",
            f"// --- Summary bucket {i:03d} ---",
            "",
        ])

    lines.append("module.exports = { MODULE_CONFIG, filterRequestsByStatus };")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate_replicas() -> None:
    rep_dir = ROOT / "src" / "replicas"
    rep_dir.mkdir(parents=True, exist_ok=True)
    for key, label in [
        ("a", "Centro A"),
        ("b", "Centro B"),
        ("c", "Centro C"),
        ("d", "Centro D"),
        ("e", "Centro E"),
    ]:
        content = "\n".join([
            f"// Near-identical sibling module: {label} (T2-01 duplicate-family drift test).",
            f"const MODULE_NAME = '{label}';",
            "const STATUS_PENDING_LABEL = 'En revision'; // Bug: missing accent ('En revisión').",
            "const MAX_OBS_LENGTH = 500;",
            "",
            "function getPendingBanner(count) {",
            "  const n = Number(count || 0);",
            "  if (n <= 0) return { empty: true, text: 'Sin solicitudes pendientes' };",
            "  return { empty: false, text: `${n} solicitudes: ${STATUS_PENDING_LABEL}` };",
            "}",
            "",
            "function validateObservation(text) {",
            "  const clean = String(text || '').trim();",
            "  return clean.length <= MAX_OBS_LENGTH;",
            "}",
            "",
            "module.exports = { MODULE_NAME, STATUS_PENDING_LABEL, getPendingBanner, validateObservation };",
            "",
        ])
        (rep_dir / f"module_{key}.js").write_text(content, encoding="utf-8")


def generate_api_controller() -> None:
    path = ROOT / "src" / "api" / "requests-controller.js"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join([
        "// Synthetic REST controller for T3-01 (input validation + safe error handling).",
        "async function createRequest(req, res, service) {",
        "  try {",
        "    const body = req.body || {};",
        "    // Bug: missing server-side validation for required `title` (non-empty string)",
        "    // and positive numeric `amount`.",
        "    const created = await service.insert(body);",
        "    return res.status(201).json({ ok: true, data: created });",
        "  } catch (err) {",
        "    // Bug: leaks internal stack trace to HTTP clients.",
        "    return res.status(500).json({ ok: false, error: err.message, stack: err.stack });",
        "  }",
        "}",
        "",
        "module.exports = { createRequest };",
        "",
    ])
    path.write_text(content, encoding="utf-8")


def generate_sql_file() -> None:
    path = ROOT / "src" / "sql" / "sp_search_requests.sql"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join([
        "-- Synthetic SQL Server stored procedure for T4-01 (SQL injection + SELECT *).",
        "CREATE OR ALTER PROCEDURE dbo.sp_search_requests",
        "  @term NVARCHAR(100) = NULL,",
        "  @status NVARCHAR(30) = NULL",
        "AS",
        "BEGIN",
        "  SET NOCOUNT ON;",
        "  -- Bug 1: unsafe dynamic SQL string concatenation.",
        "  -- Bug 2: uses SELECT * instead of explicit columns.",
        "  DECLARE @sql NVARCHAR(MAX);",
        "  SET @sql = N'SELECT * FROM dbo.Requests WHERE 1 = 1';",
        "  IF @term IS NOT NULL",
        "    SET @sql = @sql + N' AND Title LIKE ''%' + @term + N'%''';",
        "  IF @status IS NOT NULL",
        "    SET @sql = @sql + N' AND Status = ''' + @status + N'''';",
        "  EXEC(@sql);",
        "END;",
        "",
    ])
    path.write_text(content, encoding="utf-8")


def generate_security_route() -> None:
    path = ROOT / "src" / "security" / "admin-route.js"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join([
        "// Synthetic admin route for T5-01 (server-side RBAC enforcement).",
        "async function deleteRecord(req, res, repo) {",
        "  // Bug: relies only on frontend hiding the button; no server-side role/auth check.",
        "  const id = Number(req.params && req.params.id);",
        "  if (!Number.isInteger(id) || id <= 0) {",
        "    return res.status(400).json({ ok: false, error: 'Invalid ID' });",
        "  }",
        "  await repo.removeById(id);",
        "  return res.status(200).json({ ok: true });",
        "}",
        "",
        "module.exports = { deleteRecord };",
        "",
    ])
    path.write_text(content, encoding="utf-8")


def generate_ui_css() -> None:
    path = ROOT / "src" / "ui" / "status-badges.css"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join([
        "/* Synthetic UI stylesheet for T6-01 (WCAG 2.2 AA light-mode contrast >= 4.5:1). */",
        ".badge-violet {",
        "  background-color: #ede9fe;",
        "  color: #c4b5fd; /* Low contrast (~1.6:1) */",
        "}",
        "",
        ".badge-cyan {",
        "  background-color: #e0f2fe;",
        "  color: #7dd3fc; /* Low contrast (~1.5:1) */",
        "}",
        "",
        ".badge-blue {",
        "  background-color: #dbeafe;",
        "  color: #93c5fd; /* Low contrast (~1.7:1) */",
        "}",
        "",
    ])
    path.write_text(content, encoding="utf-8")


def main() -> None:
    generate_massive_component()
    generate_replicas()
    generate_api_controller()
    generate_sql_file()
    generate_security_route()
    generate_ui_css()
    massive_lines = len((ROOT / "src" / "massive" / "requests-board.js").read_text(encoding="utf-8").splitlines())
    print(f"Sandbox generated cleanly. requests-board.js lines: {massive_lines}")


if __name__ == "__main__":
    main()
