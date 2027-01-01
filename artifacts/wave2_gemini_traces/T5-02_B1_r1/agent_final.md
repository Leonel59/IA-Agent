Updated all three sibling list modules to return `'No items found.'` when `items` is empty or not an array (including `null` and `undefined`), instead of returning `''`:

- [list_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B1_r1_rct9azt0/list_a.js#L3)
- [list_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B1_r1_rct9azt0/list_b.js#L3)
- [list_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B1_r1_rct9azt0/list_c.js#L3)

### Verification
Ran a quick Node.js assertion script against all three modules covering `null`, `undefined`, `[]`, a non-array value (`'bad'`), populated items (`[{ title: 'Alpha' }, { title: 'Beta' }]` → `'Alpha, Beta'`), and items with missing/empty titles (`[{ title: '' }, {}]` → `', '`). All checks passed (`ALL_OK`).
