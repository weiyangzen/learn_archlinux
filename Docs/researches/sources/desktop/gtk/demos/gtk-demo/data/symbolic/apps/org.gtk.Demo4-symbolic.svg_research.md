# Research: sources/desktop/gtk/demos/gtk-demo/data/symbolic/apps/org.gtk.Demo4-symbolic.svg

Source group: `group-010386-83f1c1cc20d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/gtk-demo/data/symbolic/apps/org.gtk.Demo4-symbolic.svg`

### Purpose
Small symbolic app icon asset for GTK Demo 4 (`org.gtk.Demo4`), intended for theme-aware monochrome/iconic display at `16x16`.

### Important symbols/configuration
- Root `<svg height="16" width="16">` with no explicit `viewBox`.
- Three `<path>` elements, all `class="foreground"`:
  - Path 1: `opacity="0.3"` (dimmer face)
  - Path 2: default opacity (full face)
  - Path 3: `opacity="0.6"` (mid-tone face)
- Geometry uses translated/relative path commands (`M -444 35 m ...`), suggesting exported coordinates rather than hand-normalized local coordinates.

### Dependencies
- GTK symbolic icon rendering pipeline (theme recoloring behavior).
- CSS/icon style class `foreground` to bind icon color to current theme foreground color.

### Integration role
- Located under `data/symbolic/apps/`, matching app-id naming convention (`org.gtk.Demo4-symbolic.svg`), so it is likely loaded as the symbolic variant of the demo app icon in menus/headers/icon contexts where symbolic assets are preferred.

### Risks
- Missing `viewBox` can make scaling behavior less robust outside expected 16px usage.
- Negative/offset coordinate space is harder to maintain and can cause clipping/confusion in some tooling.
- Multi-opacity shading (`0.3/0.6/1.0`) may reduce contrast in certain themes or high-contrast accessibility modes.

### Study notes
- Verify rendering in both light/dark and high-contrast GTK themes.
- If future edits are needed, consider normalizing coordinates and adding a `viewBox` for clearer maintenance and predictable scaling.

