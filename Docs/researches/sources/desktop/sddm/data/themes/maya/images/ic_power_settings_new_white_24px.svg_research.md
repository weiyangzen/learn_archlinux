# Research: sources/desktop/sddm/data/themes/maya/images/ic_power_settings_new_white_24px.svg

Source group: `group-017528-1404442fd94f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/sddm/data/themes/maya/images/ic_arrow_drop_down_white_24px.svg`

- **Purpose**: 24x24 white “arrow drop-down” icon asset for the Maya SDDM theme.
- **Important symbols/configuration**:
  - Root `<svg>`: `fill="#FFFFFF"`, `viewBox="0 0 24 24"`, fixed `width/height=24`.
  - Main shape: `<path d="M7 10l5 5 5-5z"/>` (downward triangle).
  - Extra transparent canvas path: `<path ... fill="none"/>`.
- **Dependencies**: Requires SVG-capable rendering in the theme stack (typically Qt/QML in SDDM theme UI).
- **Integration role**: Likely used for dropdown/select affordances based on filename (`arrow_drop_down`).
- **Risks**:
  - Hardcoded white fill can disappear on light backgrounds.
  - Fixed 24px asset may look inconsistent if theme mixes raster/scaled icon sizes.
- **Study notes**: Minimal, Material-style path data; no strokes, no IDs/classes, no animation hooks.

### FILE: `sources/desktop/sddm/data/themes/maya/images/ic_power_settings_new_white_24px.svg`

- **Purpose**: 24x24 white power icon for power/session actions.
- **Important symbols/configuration**:
  - Root: same 24x24 viewport and global white fill.
  - Transparent background path first.
  - Main glyph path draws the power-button ring + vertical stem.
- **Dependencies**: SVG rendering support; no external assets or CSS references.
- **Integration role**: Filename indicates use in shutdown/reboot/power UI controls within the SDDM Maya theme.
- **Risks**:
  - White-only icon may fail contrast in bright UI states.
  - If theme recoloring is expected dynamically, hardcoded fill reduces flexibility.
- **Study notes**: Self-contained vector; ordering keeps non-visible canvas path separate from visible glyph.

### FILE: `sources/desktop/sddm/data/themes/maya/images/ic_refresh_white_24px.svg`

- **Purpose**: 24x24 white refresh/retry icon asset.
- **Important symbols/configuration**:
  - Root `fill="#FFFFFF"`, `viewBox="0 0 24 24"`.
  - Complex curved path defines circular refresh arrow.
  - Includes `fill="none"` full-canvas path.
- **Dependencies**: Same SVG renderer dependency; no script/style linkage.
- **Integration role**: Likely tied to refresh/reload/retry actions (e.g., session list or state reload) inferred from filename.
- **Risks**:
  - Small curved geometry can soften/blurr on non-integer scaling.
  - White-on-light backgrounds has low visibility risk.
- **Study notes**: Typical Material icon construction; geometry assumes 24dp grid alignment.

### FILE: `sources/desktop/sddm/data/themes/maya/images/ic_warning_white_24px.svg`

- **Purpose**: 24x24 white warning/alert icon (triangle with exclamation).
- **Important symbols/configuration**:
  - Root uses fixed 24x24 viewport and white fill.
  - Transparent canvas path plus visible warning glyph path.
  - Glyph includes triangle and two exclamation segments.
- **Dependencies**: SVG renderer in SDDM theme runtime.
- **Integration role**: Filename suggests warning/error state visuals in login/theme messaging.
- **Risks**:
  - Semantic color mismatch: warning icon is white, so severity must be conveyed by context/background.
  - Hardcoded fill limits adaptive theming.
- **Study notes**: Straightforward static icon; no metadata/accessibility labels embedded in SVG.

