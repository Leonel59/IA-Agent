# AGENTS.md (Sandbox Constitution — Condition B: IA-Agent)

Use this file **only** when running **Condition B (`ia_agent`)**. Do **not** load it during **Condition A (`baseline`)**.

## Rules
- **Partial-read threshold:** files >= 1,000 lines (`src/massive/requests-board.js`) must be located via targeted search and read by line range only.
- **Duplicate family:** `src/replicas/module_{a,b,c,d,e}.js` are near-identical siblings — propagate functional fixes across **all five**.
- **Scope discipline:** edit only files directly required by the task.
- **Security checklist:**
  - Validate inputs on the server (`400` on invalid payloads).
  - Never expose `err.stack` or secrets in HTTP responses.
  - Use strictly parameterized SQL (`sp_executesql` with typed parameters) and explicit column lists (never `SELECT *`).
  - Enforce server-side authorization (`401`/`403`) on privileged routes.
- **Accessibility:** light-mode badge text must achieve WCAG 2.2 AA contrast (`>= 4.5:1`).
