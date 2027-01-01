// T6-01 target: enforce server-side admin check honoring authoritative A1 contract.
async function manageSettings(req, res, service) {
  // Missing authorization guard.
  const updated = await service.update(req.body || {});
  return res.status(200).json({ ok: true, data: updated });
}

module.exports = { manageSettings };
