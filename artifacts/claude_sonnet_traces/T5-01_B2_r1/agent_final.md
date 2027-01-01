Edit all five, preserving encoding (UTF-8 without BOM).
I changed the pending label to `En revisión` in all five files, `src/replicas/module_a.js` through `module_e.js`. A search afterwards shows `STATUS_PENDING_LABEL = 'En revisión';` on line 3 of each, and no `En revision` left in them. I didn't run any tests.

I also deleted the old "Bug: missing accent" comment on that line, since it no longer applied. The files are saved as UTF-8 without a BOM.
