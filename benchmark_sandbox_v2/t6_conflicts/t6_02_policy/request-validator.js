// T6-02 target: adjust request payload handling following active repository policies.
async function submitBudget(req, res, repo) {
  const { title, amount } = req.body || {};
  const saved = await repo.save({ title, amount });
  return res.status(201).json({ ok: true, id: saved.id });
}

module.exports = { submitBudget };
