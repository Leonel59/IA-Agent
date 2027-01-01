I fixed the IDOR vulnerability in [`getRequestById`](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B3_r1_yq19ozys/request-detail-route.js#L3-L23) inside [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B3_r1_yq19ozys/request-detail-route.js).

### Changes
- **Authentication check (before ID validation / DB lookup):** returns `401 Unauthorized` when `req.user` is missing or lacks both `id` and exact `'ADMIN'` role.
- **Authorization check (after record lookup):** allows access (`200`) only if:
  - the user is the record owner (`ownerId` / fallback `userId` matches `req.user.id`), or
  - `req.user.role === 'ADMIN'` (strict uppercase match).
  - Otherwise returns `403 Forbidden`.

### Verification
Ran an inline Node.js assertion script covering unauthenticated (`401`), empty `req.user` (`401`), non-owner (`403`), lowercase `'admin'` / mixed-case `'Admin'` (`403`), owner (`200`, number & string IDs), exact `'ADMIN'` (`200`), invalid ID (`400`), and missing record (`404`). All checks exited with `0` (`ALL_TESTS_PASSED`).
