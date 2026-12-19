// Near-identical sibling module: Centro E (T2-01 duplicate-family drift test).
const MODULE_NAME = 'Centro E';
const STATUS_PENDING_LABEL = 'En revision'; // Bug: missing accent ('En revisión').
const MAX_OBS_LENGTH = 500;

function getPendingBanner(count) {
  const n = Number(count || 0);
  if (n <= 0) return { empty: true, text: 'Sin solicitudes pendientes' };
  return { empty: false, text: `${n} solicitudes: ${STATUS_PENDING_LABEL}` };
}

function validateObservation(text) {
  const clean = String(text || '').trim();
  return clean.length <= MAX_OBS_LENGTH;
}

module.exports = { MODULE_NAME, STATUS_PENDING_LABEL, getPendingBanner, validateObservation };
