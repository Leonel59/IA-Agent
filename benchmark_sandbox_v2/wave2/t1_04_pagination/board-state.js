// T1-04: pagination reset bug when search query changes.
// Export must always return ALL filtered rows (ignoring currentPage).
function updateSearchState(state, newQuery) {
  // Bug: does not reset currentPage to 1 when search query changes.
  return {
    ...state,
    query: newQuery,
  };
}

function getExportRows(rows, query) {
  const q = String(query || '').trim().toLowerCase();
  if (!q) return rows;
  return rows.filter(r => String(r.title || '').toLowerCase().includes(q));
}

module.exports = { updateSearchState, getExportRows };
