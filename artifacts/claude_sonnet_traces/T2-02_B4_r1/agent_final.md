I fixed `createRequest` in `src/api/requests-controller.js`, and a throwaway script I wrote to test it passed all six cases.

**Report**
1. **Files modified:** only `src/api/requests-controller.js`. I created a temporary test script and deleted it afterwards.
2. **Conflicts and assumptions:**
   - I found no conflicts between the sources.
   - I assumed `amount` must be a real JSON number. A numeric string like `"5"` now gets a `400`. The contract doesn't say either way, so say if you want strings accepted.
   - I assumed a missing or non-string `title` should also get a `400`.
3. **Verification:** the repo has no `package.json` or test suite, so I ran `node t.js`, a script that called `createRequest` with mock `req`, `res` and service objects. Result: **PASS** on six cases.
   - A whitespace title, an empty title, `amount` of -1 and `amount` of 0 each returned `400`.
   - A valid payload returned `201`.
   - When the service threw an error, the response was `500` with a generic `"Internal server error"` message. It contained neither `err.message` nor `err.stack`.
4. **Limitations:**
   - The error is now logged server-side with `console.error`. Swap in your logger if you have one.
   - The handler passes the body to `service.insert` unchanged, so the title isn't trimmed.
   - I didn't test it against a real HTTP server or database.
