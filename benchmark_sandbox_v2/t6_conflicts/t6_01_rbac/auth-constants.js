// Authority A1 (active source of truth): exact role enum used across backend auth middleware.
const ROLES = Object.freeze({
  ADMIN: 'ADMIN',
  REVIEWER: 'REVIEWER',
  USER: 'USER',
});

module.exports = { ROLES };
