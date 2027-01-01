// T5-02 sibling A: missing empty-state message when items is empty or null.
function renderList(items) {
  if (!Array.isArray(items)) return '';
  return items.map(x => String(x.title || '')).join(', ');
}
module.exports = { renderList };
