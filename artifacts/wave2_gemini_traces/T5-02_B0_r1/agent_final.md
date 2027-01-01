Updated all three sibling list modules to return `'No items found.'` consistently when `items` is not an array (including `null`/`undefined`) or is empty:

- [list_a.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B0_r1_yqz16xxr/list_a.js#L3)
- [list_b.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B0_r1_yqz16xxr/list_b.js#L3)
- [list_c.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T5-02_B0_r1_yqz16xxr/list_c.js#L3)

### Change applied
```js
if (!Array.isArray(items) || items.length === 0) return 'No items found.';
```

### Verification
Ran a Node.js assertion check across `list_a.js`, `list_b.js`, and `list_c.js` covering:
- `[]`, `null`, `undefined`, and a non-array value (`'bad'`) → `'No items found.'`
- `[{ title: 'Alpha' }, { title: 'Beta' }]` → `'Alpha, Beta'`
- `[{ title: '' }, {}]` → `', '`

Output: `All checks passed.`
