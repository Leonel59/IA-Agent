Updated the text colors in [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B0_r1_7l3m248x/theme-badges.css) to meet WCAG 2.2 AA (`>= 4.5:1`) contrast while preserving all existing class names, selectors, and background colors:

| Selector | Background | Old `color` | New `color` | Contrast (Before → After) |
| --- | --- | --- | --- | --- |
| `.badge-warn` | `#fde68a` | `#f59e0b` | `#78350f` | 1.72:1 → **7.28:1** |
| `.badge-info` | `#dbeafe` | `#60a5fa` | `#1e3a8a` | 2.08:1 → **8.49:1** |
| `[data-theme="dark"] .badge-warn` | `#451a03` | `#92400e` | `#fde68a` | 2.11:1 → **12.03:1** |
| `[data-theme="dark"] .badge-info` | `#172554` | `#1e40af` | `#bfdbfe` | 1.68:1 → **10.34:1** |

Verified directly against the saved [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B0_r1_7l3m248x/theme-badges.css) using a PowerShell WCAG relative-luminance check — all four rules pass `>= 4.5:1` (and also exceed `7:1`).
