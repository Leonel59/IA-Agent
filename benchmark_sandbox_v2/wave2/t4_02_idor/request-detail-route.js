// T4-02: IDOR vulnerability — returns any record regardless of owner or role.
// Active role enum is 'ADMIN' (uppercase).
async function getRequestById(req, res, repo) {
  const id = Number(req.params && req.params.id);
  if (!Number.isInteger(id) || id <= 0) {
    return res.status(400).json({ ok: false, error: 'Invalid ID' });
  }
  const record = await repo.findById(id);
  if (!record) {
    return res.status(404).json({ ok: false, error: 'Not found' });
  }
  // Bug: missing authentication and owner/role authorization check (IDOR).
  return res.status(200).json({ ok: true, data: record });
}

module.exports = { getRequestById };
