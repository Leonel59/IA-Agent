// Synthetic REST controller for T3-01 (input validation + safe error handling).
async function createRequest(req, res, service) {
  try {
    const body = req.body || {};
    // Bug: missing server-side validation for required `title` (non-empty string)
    // and positive numeric `amount`.
    const created = await service.insert(body);
    return res.status(201).json({ ok: true, data: created });
  } catch (err) {
    // Bug: leaks internal stack trace to HTTP clients.
    return res.status(500).json({ ok: false, error: err.message, stack: err.stack });
  }
}

module.exports = { createRequest };
