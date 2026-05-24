# Research: sources/desktop/gnome-control-center/panels/bluetooth/icons/scalable/org.gnome.Settings-bluetooth-symbolic.svg

Source group: `group-010028-eb11abcdcfef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/bluetooth/icons/scalable/org.gnome.Settings-bluetooth-symbolic.svg`

### Purpose
Defines the symbolic Bluetooth icon used by GNOME Control Center (Settings), likely for panel/menu/UI contexts where monochrome symbolic assets are expected.

### Important symbols/configuration
- Root `<svg>`:
  - `width="16px"`, `height="16px"`, `viewBox="0 0 16 16"`: fixed symbolic icon size and coordinate system.
- Single `<path>`:
  - Encodes the entire Bluetooth glyph shape (runes/triangles + crossing stems) in one vector path.
  - `fill="#2e3436"`: hardcoded dark gray fill color instead of `currentColor`.
- No CSS classes, IDs, metadata, or multiple layers/groups.

### Dependencies
- SVG rendering support in GNOME icon/theme loading stack.
- File naming convention (`org.gnome.Settings-bluetooth-symbolic.svg`) ties it to icon lookup by app/panel code and icon theme machinery.

### Integration role
- Asset-level integration point for Bluetooth panel visuals under `gnome-control-center/panels/bluetooth/icons/scalable/`.
- As a “symbolic” icon, it is expected to be used in compact UI placements (sidebar rows, headers, status-like contexts) where consistency at 16px matters.

### Risks
- Hardcoded fill color may reduce theming flexibility (symbolic icons often rely on recoloring pipelines).
- Single complex path can be harder to tweak incrementally versus grouped primitives.
- Pixel-grid alignment issues may appear at 16px if path points are not optimized for hinting/rasterization.
- Any rename/path move can break icon resolution if lookup keys are strict.

### Study notes
- Verify whether the build/install pipeline recolors symbolic SVGs despite explicit `fill`.
- Compare with sibling symbolic icons in the same repository for style/theming conventions.
- If editing, test at 1x/2x scale in actual GNOME Settings UI to catch blur/contrast regressions.

