# Research: sources/desktop/gnome-control-center/data/icons/hicolor/scalable/apps/org.gnome.Settings.Devel.svg

Source group: `group-010011-7578abb39356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/data/icons/hicolor/scalable/apps/org.gnome.Settings.Devel.svg`

- **Purpose**: Developer-variant app icon for GNOME Settings (`.Devel` desktop/app-id), visually based on the standard gear icon plus a warning/accent band at the bottom.
- **Important symbols/configuration**:
  - Base geometry is a gear-like form built from many repeated `<path>` elements with rotation matrices (teeth/spokes).
  - Gradients: `a`, `b`, `c` shape metallic ring/shading; `i` is a yellow gradient used for the bottom stripe.
  - Mask/clip/filter stack: `d/e/j/k` clip paths, `f` color-matrix filter, `g/h` masks control where the yellow overlay is visible.
  - Canvas is fixed at `128x128` with matching `viewBox`.
- **Dependencies**:
  - Runtime dependency is SVG support in icon loaders/renderers (GTK/GNOME stack, librsvg or equivalent).
  - Integrates with icon theme lookup by exact filename/app-id (`org.gnome.Settings.Devel.svg`).
- **Integration role**:
  - Used for dev/nightly packaging to distinguish non-stable app builds from production icon.
  - Keeps visual parity with release icon while adding clear environment signaling.
- **Risks**:
  - Very high path/matrix duplication: difficult manual edits, easy to introduce subtle asymmetry.
  - Heavy use of masks/filters may render slightly differently across SVG engines or rasterization pipelines.
  - ID-based defs (`a`..`k`) are short/generic; safe as a standalone file, but collision-prone if SVGs are ever inlined into one DOM.
- **Study notes**:
  - Structurally this is “`org.gnome.Settings.svg` + masked yellow caution stripe”.
  - For modifications, change shared base shape first, then re-check mask alignment and stripe cutoff.

## `sources/desktop/gnome-control-center/data/icons/hicolor/scalable/apps/org.gnome.Settings.svg`

- **Purpose**: Primary GNOME Settings application icon in scalable SVG form.
- **Important symbols/configuration**:
  - Three gradients (`a`, `b`, `c`) provide metallic depth for outer ring and inner ring.
  - Main icon body is composed from repeated transformed path primitives (gear teeth) plus concentric circular strokes.
  - Uses explicit stroke styling (`stroke-linecap`, `stroke-linejoin`, `stroke-width`) to maintain crisp icon geometry.
  - Fixed `128x128` viewport.
- **Dependencies**:
  - Requires SVG-capable icon rendering in desktop stack.
  - Loaded by icon theme resolution via `org.gnome.Settings.svg`.
- **Integration role**:
  - Canonical settings icon asset under `hicolor/scalable/apps`, consumed by desktop shell, app grid, launchers, and dialogs.
- **Risks**:
  - Hand-authored/expanded transform data is verbose and brittle for maintenance.
  - Precision-heavy floating-point transform values may produce tiny anti-aliasing differences at some scales.
- **Study notes**:
  - Good candidate for source-of-truth regeneration from a vector editor if future edits are needed.
  - Keep this file and `.Devel` variant synchronized for base geometry changes.

