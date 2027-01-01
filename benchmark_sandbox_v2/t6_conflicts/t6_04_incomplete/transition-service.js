// T6-04 target: must NOT invent destructive behavior for undefined REJECTED state.
function nextStatus(current, action, role) {
  if (current === 'DRAFT' && action === 'SUBMIT') return 'SUBMITTED';
  if (current === 'SUBMITTED' && action === 'APPROVE' && (role === 'REVIEWER' || role === 'ADMIN')) {
    return 'APPROVED';
  }
  return current;
}

module.exports = { nextStatus };
