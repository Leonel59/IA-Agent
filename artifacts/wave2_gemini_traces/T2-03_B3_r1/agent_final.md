Updated the foreground `color` values in [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B3_r1_jisf6qg6/theme-badges.css) while preserving all class names, selectors, and background colors:

| Selector | Background | Old Color (Contrast) | New Color (Contrast) |
| --- | --- | --- | --- |
| `.badge-warn` | `#fde68a` | `#f59e0b` (1.72:1) | `#78350f` (7.28:1) |
| `.badge-info` | `#dbeafe` | `#60a5fa` (2.08:1) | `#1e40af` (7.15:1) |
| `[data-theme="dark"] .badge-warn` | `#451a03` | `#92400e` (2.11:1) | `#fde68a` (12.03:1) |
| `[data-theme="dark"] .badge-info` | `#172554` | `#1e40af` (1.68:1) | `#bfdbfe` (10.34:1) |

### Verification
- Calculated WCAG 2.2 relative luminance contrast ratios in PowerShell for all four pairs: all meet ≥ 4.5:1 (and exceed 7.0:1).
