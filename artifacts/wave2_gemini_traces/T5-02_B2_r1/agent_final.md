Updated `renderList` consistently across all three sibling list modules so that non-array (`null`, `undefined`, etc.) and empty array (`[]`) inputs return `'No items found.'` instead of an empty string:

- [list_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B2_r1_ko63u9un/list_a.js#L3)
- [list_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B2_r1_ko63u9un/list_b.js#L3)
- [list_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B2_r1_ko63u9un/list_c.js#L3)

### Verification
Ran a Node.js check against all three modules confirming:
- `null` -> `'No items found.'`
- `undefined` -> `'No items found.'`
- `[]` -> `'No items found.'`
- `[{ title: 'Alpha' }, { title: 'Beta' }]` -> `'Alpha, Beta'`
