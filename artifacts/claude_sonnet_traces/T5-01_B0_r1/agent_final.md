I changed `En revision` to `En revisión` in all five mirrored copies: `module_a.js` through `module_e.js` in `src/replicas/`. A search of the workspace found no other occurrences. I didn't run any tests.

I also removed the `// Bug: missing accent` comment that sat on each of those lines. I rewrote the files as UTF-8 without a BOM, so the accent should display correctly.
