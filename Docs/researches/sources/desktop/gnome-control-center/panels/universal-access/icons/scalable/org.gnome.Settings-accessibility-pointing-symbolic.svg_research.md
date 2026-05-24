# Research: sources/desktop/gnome-control-center/panels/universal-access/icons/scalable/org.gnome.Settings-accessibility-pointing-symbolic.svg

Source group: `group-010140-8a90391e1e23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `org.gnome.Settings-accessibility-hearing-symbolic.svg`
- **Purpose:** 16×16 symbolic icon for the Universal Access “hearing” category in GNOME Settings.
- **Important symbols/config:** Root `<svg>` uses `width/height="16px"` and `viewBox="0 0 16 16"`; one `<path>` defines the full ear-like glyph; hardcoded `fill="#222222"`.
- **Dependencies:** Standard SVG renderer; GNOME icon lookup by filename (`org.gnome.Settings-accessibility-hearing-symbolic`).
- **Integration role:** UI asset consumed by the control-center panel/icon theme pipeline, likely shown in category lists/navigation.
- **Risks:** Hardcoded fill may reduce theme adaptability (especially dark/high-contrast themes). Path is dense and difficult to edit safely. One segment appears numerically suspicious (`... -1 1.550781 -1 1 ...`), worth validating render output.
- **Study notes:** No metadata/layers; optimization is fully flattened path data, so semantic shape editing requires vector tooling.

### `org.gnome.Settings-accessibility-pointing-symbolic.svg`
- **Purpose:** Symbolic icon representing pointing/mouse accessibility features.
- **Important symbols/config:** 16×16 canvas, single path combining monitor-like frame plus pointer/arrow motif; `fill="#222222"`.
- **Dependencies:** SVG support and GNOME symbolic icon naming convention.
- **Integration role:** Visual identifier for pointing & clicking accessibility subsection.
- **Risks:** Fixed dark fill can clash under some themes. Combined path makes partial tweaks (frame vs pointer) harder than multi-path structure.
- **Study notes:** Geometry mixes rounded-rect UI container and cursor/action shape, reinforcing “input device” semantics at very small size.

### `org.gnome.Settings-accessibility-seeing-symbolic.svg`
- **Purpose:** Symbolic icon for vision/seeing accessibility options.
- **Important symbols/config:** 16×16 SVG, one path encoding eye outline + iris/pupil circle-like forms; `fill="#222222"`.
- **Dependencies:** SVG renderer and icon-name resolution.
- **Integration role:** Category glyph for visual accessibility controls.
- **Risks:** At 16px, internal eye detail can lose clarity on low-DPI scaling. Hardcoded fill may not fully respect dynamic theming.
- **Study notes:** Path structure shows explicit outer eye contour and inner circular focus, matching common “visibility” iconography.

### `org.gnome.Settings-accessibility-symbolic.svg`
- **Purpose:** Generic accessibility icon (person figure), likely top-level Universal Access marker.
- **Important symbols/config:** 16×16 viewport; single path draws head + body/arms; `fill="#222222"`.
- **Dependencies:** SVG parser and GNOME resource lookup by canonical name.
- **Integration role:** Primary icon for accessibility section and/or fallback when no subcategory icon is used.
- **Risks:** Single-color fixed fill may not adapt ideally across all themes; simplified human figure can be visually ambiguous at tiny sizes if anti-aliasing is poor.
- **Study notes:** Most semantically broad asset in this set; naming lacks suffix qualifier (hearing/typing/etc.), suggesting default/category root usage.

### `org.gnome.Settings-accessibility-typing-symbolic.svg`
- **Purpose:** Symbolic icon for keyboard/typing accessibility features.
- **Important symbols/config:** 16×16 SVG; one long path encodes keyboard chassis plus multiple keycaps; `fill="#222222"`.
- **Dependencies:** SVG rendering and GNOME icon naming.
- **Integration role:** Used where typing/keyboard assistance options are presented.
- **Risks:** Very dense path with many repeated key blocks increases maintenance cost and risk of accidental deformation during manual edits. Fixed fill impacts theme flexibility.
- **Study notes:** Repetition indicates manual/vector-exported key grid; if future edits are needed, regenerating from source vector file is safer than hand-editing path numbers.

### `org.gnome.Settings-accessibility-zoom-symbolic.svg`
- **Purpose:** Symbolic icon for magnification/zoom accessibility features.
- **Important symbols/config:** 16×16 root; single path builds magnifying-glass circle/handle plus “+” sign; `fill="#222222"`.
- **Dependencies:** SVG support and GNOME symbolic icon name mapping.
- **Integration role:** Visual cue for screen magnifier/zoom settings.
- **Risks:** Small plus sign may blur at some scales; hardcoded color may reduce contrast in theme variants.
- **Study notes:** Includes both search-lens metaphor and explicit plus marker, making “magnify” intent clear even at compact UI sizes.

