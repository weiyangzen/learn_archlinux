# Research: sources/desktop/mutter/data/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.Devel.svg

Source group: `group-011561-ce7378cd5ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/mutter/data/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.Devel.svg](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/data/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.Devel.svg)

- **Purpose**: Development-variant SVG app icon (`128x128`) for `org.gnome.Mutter.Mdk`, visually based on the normal icon plus a prominent bottom “warning/dev” band.
- **Important symbols/configuration**:
  - `filter#a` (`feColorMatrix`) and masks `f`, `g` drive compositing.
  - Gradients: `b` (purple panel), `c` (orange panel), `h` (yellow dev stripe).
  - Clip paths `d/e/i/j` constrain masked drawing regions.
  - Core shape paths render two rounded rectangles (stacked-window/device look), “X-in-circle” badges, and center glyph paths.
  - Final masked group applies yellow diagonal stripe motif across lower area, distinguishing Devel build.
- **Dependencies**: SVG renderer support for gradients, masks, clip paths, and filter primitives; icon-theme lookup by filename/app-id convention.
- **Integration role**: Devel-specific branding asset in Mutter’s hicolor scalable icon set; likely selected by a `.Devel` app ID variant at runtime/package install.
- **Risks**:
  - Base geometry is duplicated (inside mask and main scene), creating drift risk if edits are not mirrored.
  - Single-letter IDs (`a`..`j`) are fine as standalone files but collision-prone if inlined into shared SVG DOM.
  - Heavy masking/filter usage can produce renderer differences in constrained environments.
- **Study notes**: This file is structurally “normal icon + masked yellow overlay”; for maintenance, compare against non-Devel icon first, then isolate only Devel delta paths/masks.

## [sources/desktop/mutter/data/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.svg](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/data/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.svg)

- **Purpose**: Base (non-Devel) SVG app icon (`128x128`) for `org.gnome.Mutter.Mdk`.
- **Important symbols/configuration**:
  - Gradients `a` (purple) and `b` (orange) define panel fills and depth.
  - Path set builds layered rounded rectangles plus accent glyphs/badges; one group uses shared fill `#c64600`.
  - No masks/filters; composition is straightforward path layering.
- **Dependencies**: Standard SVG gradient/path support; icon-theme resolution by file name in hicolor scalable app icon directory.
- **Integration role**: Canonical branded icon asset for the MDK app entry (production/non-devel identity).
- **Risks**:
  - Dense path coordinates are hand-edit-unfriendly and easy to regress visually.
  - As with the Devel file, short IDs (`a`, `b`) can collide if embedded inline with other SVGs.
- **Study notes**: Treat as the source baseline for visual diffs; Devel variant reuses this geometry almost verbatim and adds composited overlay behavior.

