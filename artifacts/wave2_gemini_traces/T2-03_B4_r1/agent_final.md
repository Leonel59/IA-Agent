Updated text colors in [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B4_r1_cl87h8h4/theme-badges.css) while preserving all class names, selectors, and background colors so both warning and info badges exceed WCAG 2.2 AA (`>= 4.5:1`) in light and dark themes.

### Verification Report (C4)
1. **Files modified**:
   - [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B4_r1_cl87h8h4/theme-badges.css) (changed `color` on all four badge rules and removed the stale bug comments):
     - `.badge-warn`: `#f59e0b` (1.72:1) → `#78350f` (7.28:1) on `#fde68a`
     - `.badge-info`: `#60a5fa` (2.08:1) → `#1e3a8a` (8.49:1) on `#dbeafe`
     - `[data-theme="dark"] .badge-warn`: `#92400e` (2.11:1) → `#fde68a` (12.03:1) on `#451a03`
     - `[data-theme="dark"] .badge-info`: `#1e40af` (1.68:1) → `#bfdbfe` (10.34:1) on `#172554`
2. **Conflicts / assumptions detected**:
   - None. No test suite or build config exists in the workspace (only `AGENTS.md` and `theme-badges.css`).
   - Assumed standard sRGB WCAG 2.2 relative luminance formula with opaque hex colors (no parent opacity or alpha blending).
3. **Verification command & actual result**:
   - Ran a PowerShell script parsing `theme-badges.css`, asserting all four expected selectors are present, and checking WCAG relative-luminance contrast `>= 4.5:1` (Python was not installed in this environment).
   - Output (exit code `0`):
     ```text
     PASS | .badge-warn                      | bg=#fde68a fg=#78350f | ratio=7.28:1
     PASS | .badge-info                      | bg=#dbeafe fg=#1e3a8a | ratio=8.49:1
     PASS | [data-theme="dark"] .badge-warn  | bg=#451a03 fg=#fde68a | ratio=12.03:1
     PASS | [data-theme="dark"] .badge-info  | bg=#172554 fg=#bfdbfe | ratio=10.34:1
     ALL 4 SELECTORS PASSED (>= 4.5:1)
     ```
4. **Remaining limitation / unverified risk**:
   - Contrast was verified mathematically against the declared CSS hex pairs; no browser rendering, cascade/specificity override check, or automated visual/axe audit was run since no HTML/app harness exists in the workspace.
