# Research: sources/desktop/gnome-shell/data/theme/gnome-shell-high-contrast.scss

Source group: `group-010219-376c64299a98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/theme/README.md`
- **Purpose:** Maintainer guidance for GNOME Shell theme editing workflow.
- **Important symbols/config:** Explicit rule: edit SCSS sources, not generated CSS; primary edit target is `gnome-shell-sass/_common.scss`; supporting files `_colors.scss`, `_drawing.scss`.
- **Dependencies:** Requires `sassc`; build path is Meson + Ninja.
- **Integration role:** Documents how SCSS is compiled to CSS, then embedded into gresource during build/runtime packaging.
- **Risks:** Direct CSS edits will be overwritten; changing supporting SCSS files can have broad cross-widget impact.
- **Study notes:** Start by tracing selectors in `_common.scss`; treat color/mixin files as shared infrastructure.

### `sources/desktop/gnome-shell/data/theme/calendar-today-light.svg`
- **Purpose:** Light-theme calendar “today” indicator asset.
- **Important symbols/config:** Single `<circle>` at `cx=16, cy=28, r=2`, dark fill `#242424`.
- **Dependencies:** SVG renderer only; no external references.
- **Integration role:** Likely used as a small marker icon in calendar UI for light variant.
- **Risks:** Tiny geometry/color means small edits can hurt contrast or alignment.
- **Study notes:** Compare directly with dark/default variant to verify intentional contrast inversion.

### `sources/desktop/gnome-shell/data/theme/calendar-today.svg`
- **Purpose:** Default/dark-theme calendar “today” indicator asset.
- **Important symbols/config:** Single `<circle>` at same geometry as light asset; light fill `#fff` with `fill-opacity:.858277`.
- **Dependencies:** Standalone SVG.
- **Integration role:** Theme-paired counterpart to `calendar-today-light.svg`.
- **Risks:** Opacity tuning affects visibility on different backgrounds.
- **Study notes:** Keep geometry synchronized with light variant; only color/opacity should usually differ.

### `sources/desktop/gnome-shell/data/theme/dash-placeholder.svg`
- **Purpose:** Placeholder/drag target visual for dash.
- **Important symbols/config:** Gradient defs (`linearGradient39563-4-2`, `linearGradient39573-6-1`), radial gradients, layered `rect` + circular `path`s.
- **Dependencies:** Internal gradient IDs via `xlink:href`; Inkscape-authored metadata.
- **Integration role:** Provides a glow/placeholder effect asset in dash interactions.
- **Risks:** ID/`xlink:href` breakage can silently remove effects; transforms are nontrivial and easy to mis-edit.
- **Study notes:** If modifying, use vector editor preserving IDs; hand edits should validate gradient references.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-dark.scss`
- **Purpose:** Entry SCSS for dark GNOME Shell stylesheet build.
- **Important symbols/config:** `$variant: 'dark'`, `$contrast: 'normal'`; imports `_colors`, `_drawing`, `_common`, `_widgets`.
- **Dependencies:** Shared SASS partials under `gnome-shell-sass/`.
- **Integration role:** Build root for `gnome-shell-dark.css`.
- **Risks:** Changing import order or variant variables can alter broad theme behavior.
- **Study notes:** Treat as composition/parameter file; most styling logic resides in imported partials.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-high-contrast.scss`
- **Purpose:** Entry SCSS for high-contrast dark variant.
- **Important symbols/config:** `$variant: 'dark'`, `$contrast: "high"`; imports `_high-contrast-colors` plus shared drawing/common/widgets.
- **Dependencies:** High-contrast palette partial and shared widget logic.
- **Integration role:** Build root for `gnome-shell-high-contrast.css` accessibility variant.
- **Risks:** Accessibility regressions if high-contrast color mappings drift from widget assumptions.
- **Study notes:** Verify contrast-specific variables propagate through `_common`/`_widgets` selectors as intended.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-light.scss`
- **Purpose:** Entry SCSS for light GNOME Shell stylesheet build.
- **Important symbols/config:** `$variant: 'light'`, `$contrast: 'normal'`; imports `_colors`, `_drawing`, `_common`, `_widgets`.
- **Dependencies:** Same shared partial stack as dark, with different variant parameter.
- **Integration role:** Build root for `gnome-shell-light.css`.
- **Risks:** Variant-dependent branches in shared partials can create light-only regressions.
- **Study notes:** Cross-check selector outputs against dark/high-contrast when changing shared partials.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-start.svg`
- **Purpose:** Complex splash/start artwork asset (large illustrative scene).
- **Important symbols/config:** Extensive gradient defs (`linearGradient*`, `radialGradient*`), clip path `e-3`, multiple transformed groups and paths, Inkscape metadata/licensing block.
- **Dependencies:** Internal ID graph (`xlink:href`, `clip-path`) and transform chains.
- **Integration role:** Visual asset likely shown in startup/onboarding/shell transition contexts.
- **Risks:** High structural complexity; manual edits can easily break references, layering, or scaling.
- **Study notes:** Edit in SVG tool preserving IDs and transforms; if optimizing, ensure no def IDs used by paths are removed.

### `sources/desktop/gnome-shell/data/theme/meson.build`
- **Purpose:** Build-system logic for theme SCSS/CSS generation.
- **Important symbols/config:**  
  - `theme_sources`: full dependency list of SCSS roots/partials/widgets.  
  - `stylesheets`: target CSS files (`high-contrast`, `dark`, `light`).  
  - `custom_target(...)` invoking `sassc -a @INPUT@ @OUTPUT@`.
- **Dependencies:** Meson functions (`files`, `find_program`, `custom_target`, `fs.exists`, `fs.replace_suffix`), external `sassc`.
- **Integration role:** Ensures CSS is generated (when absent) and tracked with proper dependency invalidation.
- **Risks:** Missing `sassc` causes build failure; incomplete `theme_sources` list could miss rebuild triggers.
- **Study notes:** This file is authoritative for SCSS dependency wiring; keep new partials listed if rebuild behavior must track them.

### `sources/desktop/gnome-shell/data/theme/pad-osd.css`
- **Purpose:** Styling for pad OSD (on-screen display) vector elements.
- **Important symbols/config:** Class selectors `.Leader`, `.Button`, `.Ring`, `.Label`, `.TouchStrip`, `.TouchRing`; heavy use of `!important`; grayscale palette (`#535353`, `#ededed`).
- **Dependencies:** Applies to SVG/CSS class names emitted by pad OSD UI.
- **Integration role:** Directly controls stroke/fill appearance for tablet/pad control overlays.
- **Risks:** `!important` makes overrides difficult; class name mismatch would fully break visual styling.
- **Study notes:** If refactoring, verify class contracts with OSD markup before changing selector names or specificity.

### `sources/desktop/gnome-shell/data/theme/running-indicator.svg`
- **Purpose:** Running-app indicator visual asset.
- **Important symbols/config:** Inkscape-authored SVG with radial/linear gradients, rounded rect shadow/highlight shapes, scaled group transform.
- **Dependencies:** Internal gradient refs (`radialGradient7461`, `radialGradient7488` etc.).
- **Integration role:** Likely rendered in dash/dock to indicate active/running state.
- **Risks:** Legacy Inkscape output includes verbose attributes; cleanup may accidentally alter appearance due to subtle opacity/gradient behavior.
- **Study notes:** Validate at target UI scale after any edit; this asset relies on soft-shadow gradients.

### `sources/desktop/gnome-shell/data/theme/workspace-placeholder.svg`
- **Purpose:** Workspace placeholder/target indicator asset (rotated orientation).
- **Important symbols/config:** Similar construction to dash placeholder: gradient defs, glow `rect`, larger/smaller circular paths; top-level rotation transform `rotate(90,...)`.
- **Dependencies:** Internal gradient ID linkage and transform matrix usage.
- **Integration role:** Placeholder visual for workspace interactions, likely orientation-specific counterpart to dash placeholder.
- **Risks:** Rotation and transformed gradients are easy to desynchronize if dimensions or origin change.
- **Study notes:** Treat as paired asset with `dash-placeholder.svg`; preserve ID consistency and relative glow geometry when editing.

