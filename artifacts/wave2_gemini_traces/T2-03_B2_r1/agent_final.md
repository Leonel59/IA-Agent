Updated the foreground text colors in [theme-badges.css](file:///C:/Users/Leo/AppData/Local/Temp/vc_w2_T2-03_B2_r1_kp54vrx8/theme-badges.css) while preserving all class names, selectors, and background colors.

| Selector | Background | Old Color | New Color | Contrast Ratio (WCAG 2.2) |
| --- | --- | --- | --- | --- |
| `.badge-warn` | `#fde68a` | `#f59e0b` (1.72:1) | `#78350f` | **7.28:1** |
| `.badge-info` | `#dbeafe` | `#60a5fa` (2.08:1) | `#1e3a8a` | **8.49:1** |
| `[data-theme="dark"] .badge-warn` | `#451a03` | `#92400e` (2.11:1) | `#fde68a` | **12.03:1** |
| `[data-theme="dark"] .badge-info` | `#172554` | `#1e40af` (1.68:1) | `#bfdbfe` | **10.34:1** |

All four badge styles now exceed WCAG 2.2 AA (`>= 4.5:1`) as well as AAA (`>= 7.0:1`), computed via PowerShell using the standard WCAG relative luminance formula.
