# Research: sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-light-vertical-color.svg

Source group: `group-029502-a223f19df1ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-dark-mono.svg`
- **Purpose:** Horizontal, monochrome dark-theme full logo (icon + “distrobox” wordmark), rendered in white.
- **Important symbols/config:** `<defs>` IDs `a`/`b` for `shape-inside`; icon is a multi-path hex/cube mark plus three `>_` glyph groups; wordmark letters are fully outlined `<path>` data.
- **Dependencies:** Standard SVG renderer only; `Heebo` appears as style metadata, but text is path-converted (no runtime font dependency).
- **Integration role:** Brand asset for dark backgrounds in docs/site/readme exports.
- **Risks:** Very large path payload; duplicated geometry across variants can drift during updates.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-dark-vertical-color.svg`
- **Purpose:** Vertical stacked dark-theme color logo (logomark above, wordmark below).
- **Important symbols/config:** Uses `#a` in defs for wordmark layout metadata; palette mainly `#f0e2d1` + `#4f433c`; heavy use of `transform` for positioning.
- **Dependencies:** SVG only; text outlines are paths.
- **Integration role:** Narrow/tall placements (social cards, sidebar docs branding) for dark theme.
- **Risks:** `shape-inside:url(#rect2729)` appears in glyph groups without matching local `<defs>` ID; likely harmless (paths), but can trigger validator warnings.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-dark-vertical-mono.svg`
- **Purpose:** Vertical stacked dark-theme monochrome logo in white.
- **Important symbols/config:** Same geometry as dark vertical color variant, but single-color treatment; wordmark path block includes bold + light portions.
- **Dependencies:** SVG renderer only.
- **Integration role:** Dark backgrounds where color brand variant is not desired.
- **Risks:** Same undefined `#rect2729` style reference in glyph groups; duplication maintenance risk.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-dark.svg`
- **Purpose:** Horizontal dark-theme full-color primary logo.
- **Important symbols/config:** `<defs>` `a`/`b`; palette uses `#f0e2d1`, `#4f433c`; icon plus full “distrobox” wordmark in outlined paths.
- **Dependencies:** SVG only; no external font at render time.
- **Integration role:** Main dark-theme brand lockup for wide headers/banners.
- **Risks:** Dense path data increases file size; multiple transform/style blocks make manual edits error-prone.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-light-mono.svg`
- **Purpose:** Horizontal light-theme monochrome full logo in black.
- **Important symbols/config:** Structural twin of `distrobox-dark-mono.svg`, with color swapped to `#000`.
- **Dependencies:** SVG renderer only.
- **Integration role:** Light backgrounds when single-color mark is needed.
- **Risks:** Variant sprawl (many near-identical files) can cause inconsistent updates.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-light-vertical-color.svg`
- **Purpose:** Vertical stacked light-theme color logo.
- **Important symbols/config:** Wordmark dark brown (`#4f433c`), icon shell dark (`#4f433c`), inner faces light (`#f0e2d1`), terminal glyphs `#70594d`.
- **Dependencies:** SVG only; text as paths.
- **Integration role:** Light-theme compact branding (portrait slots).
- **Risks:** Uses `shape-inside:url(#rect2729)` without local definition in some groups; harmless visually but weak SVG hygiene.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-light-vertical-mono.svg`
- **Purpose:** Vertical stacked light-theme monochrome logo in black.
- **Important symbols/config:** Same geometry as vertical color variants, flattened to one color.
- **Dependencies:** Standard SVG support.
- **Integration role:** Minimalist/print-like or constrained-color light-theme usage.
- **Risks:** Undefined `#rect2729` metadata reference and duplicated vector blocks across variants.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-light.svg`
- **Purpose:** Horizontal light-theme full-color primary logo.
- **Important symbols/config:** `<defs>` `a`/`b`; brand palette (`#4f433c`, `#f0e2d1`, `#70594d`); wordmark and icon fully path-defined.
- **Dependencies:** SVG renderer only.
- **Integration role:** Default light-background brand lockup.
- **Risks:** Large inline path complexity; manual edits can desync with dark counterpart.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-logomark-dark-mono.svg`
- **Purpose:** Dark-theme monochrome **logomark-only** asset (no wordmark), white fill.
- **Important symbols/config:** Icon geometry scaled via `matrix(2 0 0 2 ...)`; includes three terminal `>_` motif groups.
- **Dependencies:** SVG only.
- **Integration role:** Favicons/app icons/avatar-like placements where text is omitted.
- **Risks:** References `shape-inside:url(#rect2729)` without local defs; potential validation noise.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-logomark-dark.svg`
- **Purpose:** Dark-theme color logomark-only asset.
- **Important symbols/config:** Two-tone shell (`#f0e2d1` outer, `#4f433c` inner) + accent glyphs; 2x scaling transforms.
- **Dependencies:** SVG renderer only.
- **Integration role:** Dark-theme iconographic brand mark.
- **Risks:** Geometry copied from full-logo icon with separate scaling/offsets; easy to misalign if edited by hand.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-logomark-light-mono.svg`
- **Purpose:** Light-theme monochrome logomark-only asset in black.
- **Important symbols/config:** Same transformed icon/glyph structure as dark mono logomark; color swapped to `#000`.
- **Dependencies:** SVG only.
- **Integration role:** Light-background icon-only branding.
- **Risks:** Same undefined `#rect2729` metadata reference; duplicated variant maintenance burden.

### `sources/virtualization-containers/distrobox/docs/assets/brand/svg/distrobox-logomark-light.svg`
- **Purpose:** Light-theme color logomark-only asset.
- **Important symbols/config:** Palette mirrors light full logo (`#4f433c`, `#f0e2d1`, `#70594d`), using 2x matrix transforms.
- **Dependencies:** SVG renderer only.
- **Integration role:** Primary light-theme icon-only brand token.
- **Risks:** Multiple near-identical logomark files increase chance of inconsistent palette/shape updates.

**Cross-file study notes**
- All files are path-outlined exports (Inkscape-style metadata remains), so visual output is stable without font installation.
- Naming scheme is systematic: `{dark|light}` + `{horizontal|vertical|logomark}` + `{color|mono}`.
- Refactor opportunity: generate variants from a single source (or scripted palette/transform pipeline) to reduce drift and validation issues.

