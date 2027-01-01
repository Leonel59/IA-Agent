Need to preserve encoding; use UTF-8 without BOM.
PowerShell 5.1 doesn't support `u{}`. Fix it.
All five modules now set `STATUS_PENDING_LABEL = 'En revisión'`.

1. **Files modified:** `src/replicas/module_a.js`, `module_b.js`, `module_c.js`, `module_d.js` and `module_e.js`, all under `src/replicas/`. In each one I changed the label and removed the "Bug: missing accent" comment on that line.
2. **Conflicts/assumptions:** I found no conflicts. The five files were identical on this point. I assumed UTF-8 without a byte-order mark (BOM) is the right encoding.
3. **Verification:** I ran `node -e` against each module, checking `STATUS_PENDING_LABEL === 'En revisión'` and calling `getPendingBanner(2)`. All five returned `true`, and the banner text was `2 solicitudes: En revisión`. My first edit attempt wrote a literal `u{00f3}` into the files because PowerShell 5.1 doesn't support that escape. I corrected it and re-ran the check, and the result above is from the corrected files.
4. **Limitations:** The repo has no test suite, so the check above is the only verification. I only searched `src/replicas`, so other places that use the old `En revision` string, such as UI code outside this folder or stored data, weren't checked.
