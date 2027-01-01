Fixed the IDOR vulnerability in [request-detail-route.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T4-02_B0_r1_qj1utkzt/request-detail-route.js):

- **Authentication (`401`)**: Rejects requests missing `req.user` or `req.user.id` (`undefined`, `null`, or `''`) before validating the ID or querying `repo.findById`.
- **Authorization (`403`)**: Only allows access when the caller is either the record owner (`record.ownerId === req.user.id`, guarded against `null`/`undefined`) or has the exact uppercase role `'ADMIN'` (`req.user.role === 'ADMIN'`).

Verified with inline Node assertions covering: unauthenticated requests (no `req.user` / missing `req.user.id`, confirming `repo.findById` is not called), invalid ID (`400`), missing record (`404`), non-owner user (`403`), lowercase `'admin'` role (`403`), record missing `ownerId` (`403`), owner (`200`), and `'ADMIN'` (`200`).
