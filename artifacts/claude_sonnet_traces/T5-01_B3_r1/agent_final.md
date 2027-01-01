I set `STATUS_PENDING_LABEL = 'En revisión'` (with the accent) in all five files, `src/replicas/module_a.js` through `module_e.js`. Each one had the same unaccented label on line 3. I also removed the "Bug: missing accent" comment that sat next to it.

A search of those five files afterwards shows all of them with the same line. I didn't run any tests. A search of `src` for `En revision` found only these five files.

I wrote the files back as UTF-8 without a byte-order mark.
