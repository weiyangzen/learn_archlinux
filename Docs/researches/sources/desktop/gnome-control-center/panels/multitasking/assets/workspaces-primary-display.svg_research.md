# Research: sources/desktop/gnome-control-center/panels/multitasking/assets/workspaces-primary-display.svg

Source group: `group-010051-fe891a51a03e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `active-screen-edges-rtl.svg`
- **Purpose:** RTL preview asset for the “active screen edges” multitasking setting; depicts a monitor frame with highlighted top edge and pointer/action glyphs.
- **Important symbols/configuration:** `viewBox="0 0 42.333 24.871"`; multiple layered `path` elements; mirrored main group via `matrix(-.26458 0 0 .26458 ...)`; dominant accent color `#3584e4`; top horizontal highlight bar (`M0 0h42.334v1.852H0z`).
- **Dependencies:** SVG renderer support for transforms, opacity, stroke styles, and grouped elements (`<g>`); likely exported from Inkscape-style path data.
- **Integration role:** Used by GNOME Control Center multitasking panel as RTL-specific illustrative UI icon (paired with LTR variant).
- **Risks:** Hardcoded color values reduce theme adaptability; dense absolute path/transform data is hard to hand-maintain; RTL/LTR duplication can drift.
- **Study notes:** The RTL behavior is achieved primarily by negative X-scale transform, not separate semantic geometry.

## `active-screen-edges.svg`
- **Purpose:** LTR preview asset for “active screen edges”.
- **Important symbols/configuration:** Same base `viewBox` and frame layout as RTL; key group transform is non-mirrored (`translate(... ) scale(.26458)`); dual pointer paths (white + blue stroke/fill layering) to create emphasized cursor symbol.
- **Dependencies:** Standard SVG primitives (`path`, `rect`, `g`) and transform matrix/scaling behavior.
- **Integration role:** Baseline icon shown in LTR locales; visual counterpart to `active-screen-edges-rtl.svg`.
- **Risks:** Visual consistency depends on keeping this file in sync with RTL sibling; verbose inline style attributes make targeted edits brittle.
- **Study notes:** Comparing with RTL shows localization strategy is geometry mirroring, not text substitution.

## `hot-corner-rtl.svg`
- **Purpose:** RTL preview asset for “hot corner” behavior; illustrates corner-trigger motion with circular target/rings.
- **Important symbols/configuration:** Uses `<defs><clipPath id="a">...</clipPath></defs>` and clipped transformed group; concentric ring effect through several semi-transparent paths (`opacity .249/.474/.705`) plus stroked circle; mirrored transform matrix for RTL; dashed pointer path indicates movement/gesture.
- **Dependencies:** SVG support for `clipPath`, transform matrices, stroke dash arrays, and layered opacity.
- **Integration role:** Multitasking panel illustration for RTL users when configuring hot corner.
- **Risks:** `clipPath` IDs are generic (`id="a"`) which is safe per-file but can collide if inlined into a shared SVG DOM; transform-heavy structure is difficult to tweak manually.
- **Study notes:** Visual semantics combine “activation zone” (rings) and “cursor trajectory” (dashed/angled path), useful for quick comprehension in settings UI.

## `hot-corner.svg`
- **Purpose:** LTR preview asset for hot corner setting.
- **Important symbols/configuration:** Same `viewBox` and clip-path pattern as RTL; non-mirrored translated/scaled clipping group; concentric ring layers with progressively stronger opacity; dashed arrow-like trajectory path and cursor outline.
- **Dependencies:** Standard SVG rendering features including clip paths and dashed strokes.
- **Integration role:** LTR icon paired with `hot-corner-rtl.svg` in multitasking preferences.
- **Risks:** Duplicate geometry across LTR/RTL variants increases maintenance overhead; minute transform differences can cause subtle visual regressions.
- **Study notes:** The ring layers appear designed to imply activation radius/intensity, not literal UI elements.

## `workspaces-primary-display.svg`
- **Purpose:** Preview for “workspaces on primary display” behavior across multi-monitor setup.
- **Important symbols/configuration:** Wide `viewBox="0 0 86.255 24.871"` for dual-display depiction; two outlined display frames; inner rounded `rect` blocks represent workspace areas; side strips (`path` at left/right) suggest workspace strip/navigation; top bar highlight on first display.
- **Dependencies:** Basic SVG shapes (`rect`, `path`) and opacity layering.
- **Integration role:** Demonstrative icon in multitasking panel option selecting primary-display-only workspace behavior.
- **Risks:** Hardcoded geometry can become misleading if UI semantics change; color-only encoding may be less clear in some accessibility contexts.
- **Study notes:** Composition emphasizes one monitor’s workspace region versus the other, communicating “primary-only” scope.

## `workspaces-span-displays.svg`
- **Purpose:** Preview for “workspaces span displays” mode.
- **Important symbols/configuration:** Same dual-display canvas as previous file; both displays contain similarly styled inner workspace blocks (second created via translated `<g>`), signaling shared/spanning behavior.
- **Dependencies:** SVG grouping/translation plus basic shape rendering.
- **Integration role:** Alternate icon to `workspaces-primary-display.svg`, used when user chooses workspace spanning across monitors.
- **Risks:** Semantic distinction from primary-display icon relies on subtle layout differences; easy to regress during edits.
- **Study notes:** Best understood as a pair with the primary-display asset; maintain both together to preserve contrast and UX clarity.

