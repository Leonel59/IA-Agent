Fixed `filterRequestsByStatus` in [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r3_xcpt2zdb/src/massive/requests-board.js#L2168-L2180) to safely handle `null`/`undefined` `title` and `status` values, apply case-insensitive query and status matching, and preserve `MODULE_CONFIG` and all other functions unchanged.

### Report
1. **Files modified**:
   - [src/massive/requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r3_xcpt2zdb/src/massive/requests-board.js#L2168-L2180) (`+6/-2` lines in `filterRequestsByStatus`).
2. **Conflicts / assumptions detected**:
   - The in-code comment at [requests-board.js](file:///C:/Users/Leo/AppData/Local/Temp/vc_T1-01_B4_r3_xcpt2zdb/src/massive/requests-board.js#L2167) notes that the function also ignored the optional `status` parameter (not explicitly mentioned in the user report, though implied by the signature/contract). Implemented case-insensitive, trimmed `status` filtering that treats empty/`null`/`undefined` status as "no status filter".
   - Assumed no sentinel value such as `'all'` is used for `status`, as none exists in the inspected sections of the file.
3. **Verification command & actual result**:
   - Command: `node -e "const assert = require('assert'); const { MODULE_CONFIG, filterRequestsByStatus } = require('./src/massive/requests-board.js'); ... console.log('ALL_CHECKS_PASSED');"` (covering non-array `rows`, `null`/`undefined` rows, `null`/`undefined` `title` and `status`, case-insensitive query/status matching, whitespace trimming, and unchanged `MODULE_CONFIG`).
   - Result: Exit code `0`, output `ALL_CHECKS_PASSED`.
4. **Remaining limitation / unverified risk**:
   - No repository test suite exists; verification was limited to the targeted inline Node assertion script above.
   - Because the file is 3,547 lines, only the target section, export line, and top header were read per the partial-read rule.
   - Locale-specific case folding (e.g., `toLocaleLowerCase('es-HN')`) was not used in order to stay consistent with the existing `.toLowerCase()` implementation.
