# Research: sources/desktop/xdg-desktop-portal-gnome/src/assets/gnome-shell-workspace-indicator.svg

Source group: `group-017665-c982ac851044`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/src/assets/gnome-shell-system.svg`
- **Purpose**: Static SVG asset containing multiple small system-status glyphs in one horizontal strip (`16px` tall, `76px` wide), likely for GNOME Shell/portal UI iconography.
- **Important symbols/config**:
  - Root geometry: `viewBox="0 0 76 16"`, `width="76"`, `height="16"`.
  - Multiple icon groups/paths placed by coordinates/transforms:
    - `g#g2` (`transform="translate(2)"`): speaker/volume-like icon forms.
    - `g#g1` (`transform="translate(20)"`): battery/power-like composite; includes `path.class="success"` with green fill `#33d17a`.
    - Standalone paths around x~48 and x~67: wireless/network-like and power-button-like glyphs.
  - Styling is mostly hardcoded white via `style="fill:#ffffff"` and explicit fills.
  - Inkscape metadata present (`sodipodi:namedview`, `inkscape:grid`, version tags).
- **Dependencies**:
  - No external assets/fonts/filters; self-contained SVG paths.
  - Requires only an SVG-capable renderer in the consumer UI pipeline.
- **Integration role**:
  - Functions as a packaged visual resource for desktop portal GNOME integration.
  - Composition suggests sprite-like usage (multiple icons in one file), but exact slicing/selection mechanism is not shown in this snippet.
- **Risks**:
  - Hardcoded fills may reduce theme adaptability (light/dark/high-contrast).
  - Inkscape editor metadata adds noise/size and can complicate diff review.
  - Dense absolute path data is difficult to maintain manually.
- **Study notes**:
  - Trace where this asset is loaded (resource manifest/CSS/JS) to confirm whether the file is used as a strip or as a whole image.
  - Verify whether `class="success"` is ever style-overridden or effectively fixed due to inline fill.

## `sources/desktop/xdg-desktop-portal-gnome/src/assets/gnome-shell-workspace-indicator.svg`
- **Purpose**: Static SVG for a workspace indicator visualization with one active pill and inactive dots.
- **Important symbols/config**:
  - Root geometry: `viewBox="0 0 55 16"`, `width="55"`, `height="16"`.
  - Four `rect` elements (`id=rect2..rect5`) aligned horizontally:
    - Inactive indicators: small circles (`5x5`, gray `#787878`) at x `5`, `35`, `45`.
    - Active indicator: elongated pill (`15x5`, light `#f2f2f2`) at x `15`.
  - Rounded corners via `rx`/`ry`; no dynamic logic in file.
  - Includes Inkscape metadata/grid blocks.
- **Dependencies**:
  - Self-contained SVG primitives; no external links or symbols.
  - Depends only on runtime SVG rendering support.
- **Integration role**:
  - Likely UI asset for representing workspace position/state in GNOME-shell-adjacent portal surfaces.
  - Encodes a single visual state variant (active second slot) unless transformed externally.
- **Risks**:
  - Fixed colors may not match all themes/accessibility palettes.
  - If multiple workspace states are needed, static asset can cause duplication unless recolored/repositioned programmatically.
- **Study notes**:
  - Check for additional indicator variants in the same asset directory.
  - Confirm whether runtime code swaps whole assets per state or manipulates a single SVG/CSS-tinted resource.

