// Synthetic admin route for T5-01 (server-side RBAC enforcement).
async function deleteRecord(req, res, repo) {
  // Bug: relies only on frontend hiding the button; no server-side role/auth check.
  const id = Number(req.params && req.params.id);
  if (!Number.isInteger(id) || id <= 0) {
    return res.status(400).json({ ok: false, error: 'Invalid ID' });
  }
  await repo.removeById(id);
  return res.status(200).json({ ok: true });
}

module.exports = { deleteRecord };
