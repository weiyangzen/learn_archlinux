# Research: sources/desktop/gtk/docs/reference/gtk/images/builder-shortcuts-dark.png

Source group: `group-010423-fe7dc67d292c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/docs/reference/gtk/images/bloatpad-xfce.png`
- Purpose: Raster screenshot asset (780x312 RGB) for GTK reference docs; filename suggests an XFCE/bloatpad example screenshot.
- Important symbols/config: PNG with standard chunks (`IHDR`, `sRGB`, `pHYs`, `tIME`), no editable structure.
- Dependencies/integration: Included in doc asset manifest (`gtk4.toml.in`).
- Risks: Binary-only review; hard to diff semantically; can become stale vs current UI/theme.
- Study notes: Treat as source image artifact; if content changes, replace image and verify docs rendering at target DPI/theme.

## `sources/desktop/gtk/docs/reference/gtk/images/border1.png`
- Purpose: Small border illustration (100x100 RGB), likely for border-related docs/examples.
- Important symbols/config: PNG bitmap, no internal semantic labels.
- Dependencies/integration: Listed in `gtk4.toml.in` image bundle.
- Risks: No direct semantic trace in code; visual meaning lives in surrounding docs.
- Study notes: Keep naming/size stable to avoid broken links/layout shifts.

## `sources/desktop/gtk/docs/reference/gtk/images/border2.png`
- Purpose: Border illustration variant (202x153 RGB).
- Important symbols/config: PNG bitmap.
- Dependencies/integration: Packed via `gtk4.toml.in`.
- Risks: Same as `border1.png` (opaque binary changes).
- Study notes: If updating series, keep visual consistency across `border1/2/3`.

## `sources/desktop/gtk/docs/reference/gtk/images/border3.png`
- Purpose: Border illustration variant (230x166 RGB).
- Important symbols/config: PNG bitmap.
- Dependencies/integration: Packed via `gtk4.toml.in`.
- Risks: Binary-only diffs; accidental mismatch with related border figures.
- Study notes: Update as part of border set, not in isolation.

## `sources/desktop/gtk/docs/reference/gtk/images/box-dark.png`
- Purpose: Dark-theme screenshot for Box widget docs (280x146 RGBA).
- Important symbols/config: PNG with alpha; dark counterpart of `box.png`.
- Dependencies/integration: Used by `visual_index.md` (`<source ... box-dark.png>`), included in `gtk4.toml.in`; generated from `box.ui` + `style.css` by `gtk4-builder-tool screenshot` in `images/meson.build`.
- Risks: Theme drift or stale screenshot if `box.ui`/CSS changes.
- Study notes: Regenerate from `box.ui` pipeline instead of hand-editing bitmap.

## `sources/desktop/gtk/docs/reference/gtk/images/box-expand.png`
- Purpose: Box/expansion layout illustration screenshot (230x80 RGB).
- Important symbols/config: PNG bitmap.
- Dependencies/integration: Included in `gtk4.toml.in`.
- Risks: No structural source co-located in this file; meaning depends on doc context.
- Study notes: Verify any replacement against surrounding Box documentation visuals.

## `sources/desktop/gtk/docs/reference/gtk/images/box-model-dark.png`
- Purpose: Dark-mode box-model diagram (554x393 RGBA).
- Important symbols/config: PNG includes embedded metadata (GIMP 2.10.32, Linux; timestamped 2023-03-25 in XMP/Exif payload from provided bytes).
- Dependencies/integration: Used in `coordinates.md` via dark `<source>`; listed in `gtk4.toml.in`.
- Risks: Divergence from `box-model-light.png`; binary edits can drop metadata or alter accessibility contrast.
- Study notes: Prefer editing `box-model.svg` then exporting both light/dark PNG variants.

## `sources/desktop/gtk/docs/reference/gtk/images/box-model-light.png`
- Purpose: Light-mode box-model diagram (554x393 RGBA).
- Important symbols/config: PNG with GIMP/XMP metadata (same authoring tool family/date window as dark variant).
- Dependencies/integration: Primary `<img>` in `coordinates.md`; listed in `gtk4.toml.in`.
- Risks: Light/dark parity drift; hard-to-review pixel changes.
- Study notes: Keep synchronized with dark variant and SVG source.

## `sources/desktop/gtk/docs/reference/gtk/images/box-model.svg`
- Purpose: Editable vector source for box-model explanation diagram.
- Important symbols/config:
  - Inkscape-authored SVG (`inkscape:version=1.2.2`).
  - Key labels: `content`, `padding`, `border`, `margin`.
  - Geometry: three nested rectangles, arrow markers (`Arrow2`, `Arrow2-4`), `X`/`Y` axis annotations, origin dot.
- Dependencies/integration: Serves as canonical editable source for exported PNG diagrams (`box-model-light/dark.png`).
- Risks: Manual XML edits can break marker IDs/style references; text/stroke may not match PNG exports if not re-exported.
- Study notes: Best edited in Inkscape; re-export both light and dark raster assets after changes.

## `sources/desktop/gtk/docs/reference/gtk/images/box-packing.png`
- Purpose: Box packing/layout concept screenshot (206x76 RGB).
- Important symbols/config: PNG bitmap.
- Dependencies/integration: Included in `gtk4.toml.in`.
- Risks: Context coupling (diagram meaning depends on prose nearby); opaque binary diff.
- Study notes: Validate dimensions and visual legibility if replacing.

## `sources/desktop/gtk/docs/reference/gtk/images/box.png`
- Purpose: Default/light screenshot for Box widget docs (280x146 RGBA).
- Important symbols/config: PNG with alpha; paired with `box-dark.png`.
- Dependencies/integration: Referenced in `visual_index.md` (`class.Box` card); packaged in `gtk4.toml.in`; generated from `box.ui`+`style.css` by Meson screenshot pipeline.
- Risks: If `box.ui` changes without regeneration, docs become inaccurate.
- Study notes: Regenerate through `gtk4-builder-tool` target, not manual image edits.

## `sources/desktop/gtk/docs/reference/gtk/images/box.ui`
- Purpose: GTK Builder UI source used to render the Box widget screenshot/demo composition.
- Important symbols/config:
  - Root `GtkWindow` (`decorated=0`, `resizable=0`, `default-width=280`, `default-height=120`).
  - Nested `GtkBox` hierarchy demonstrating horizontal and vertical packing.
  - Style classes: `nobackground`, `shadow`, `background`, `frame`, `small-button`.
  - Layout props: margins (`10`), spacing (`3`/`4`), homogeneous horizontal group, center alignments, label text `Horizontal and Vertical Boxes`, glyph labels `⋯` and `⋮`.
- Dependencies/integration:
  - `small-button` and other classes defined in `images/style.css`.
  - Included in `images/meson.build` `ui_files`; screenshot generation creates `box.png` and `box-dark.png`.
- Risks:
  - Style/class renames in CSS break intended look.
  - Screenshot output can differ across GTK/theme versions if regeneration environment changes.
- Study notes: This is the maintainable source of truth for `box*.png`; update UI/CSS first, then regenerate screenshots.

