# Research: sources/desktop/gtk/examples/bp/icons/scalable/actions/format-justify-center-symbolic.svg

Source group: `group-010449-43408ce00867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `format-justify-center-symbolic.svg`
- **Purpose:** 16x16 symbolic action icon representing centered text alignment.
- **Important symbols/config:** Single `<path>` with four horizontal bars; top/bottom full width and middle rows shorter but centered. `viewBox="0 0 16 16"`, fixed `width/height="16px"`, `fill="#2e3436"`.
- **Dependencies:** Any SVG-capable renderer in GTK pipeline (typically icon loading through GTK/icon theme stack).
- **Integration role:** Likely mapped to a “justify center” text-formatting action in the example app’s toolbar/menu.
- **Risks:** Hardcoded fill color can reduce theme adaptability (symbolic icons are often recolored by theme); fixed 16px target may not scale crisply at non-integer sizes.
- **Study notes:** Geometry is compact and path-only (no strokes/transforms), making it lightweight and easy to rasterize.

### `format-justify-left-symbolic.svg`
- **Purpose:** 16x16 symbolic icon for left text alignment.
- **Important symbols/config:** One `<path>` drawing four bars, all left-aligned; two rows shorter (10 units) to convey ragged-right text. Same `viewBox`/size/fill pattern as sibling icons.
- **Dependencies:** SVG rendering support in the GTK/icon-loading path.
- **Integration role:** Visual affordance for a “justify left” action; paired with center/right variants for formatting controls.
- **Risks:** Same hardcoded color/theming concern; no metadata (`title`/`desc`) for standalone accessibility contexts.
- **Study notes:** Shares structural conventions with the center icon, which helps consistency in icon pack maintenance.

### `format-justify-right-symbolic.svg`
- **Purpose:** 16x16 symbolic icon for right text alignment.
- **Important symbols/config:** Single `<path>` using negative horizontal segments from x=13 to produce right-aligned bars; mirrors left-align semantics.
- **Dependencies:** GTK/icon theme SVG rendering.
- **Integration role:** Completes text-alignment action set (left/center/right) in the example UI.
- **Risks:** Hardcoded fill can conflict with dynamic symbolic recoloring; mirrored geometry encoded manually (potential maintenance mismatch if one variant changes).
- **Study notes:** Path command style differs slightly (negative widths) but output intent is symmetric to left-align icon.

### `view-fullscreen-symbolic.svg`
- **Purpose:** 16x16 symbolic icon indicating “enter fullscreen.”
- **Important symbols/config:** `<g fill="#2e3436">` with two complex `<path>` elements, each combining corner frame shapes and diagonal arrow-like movement cues.
- **Dependencies:** SVG path rendering (curves/lines) in GTK icon stack.
- **Integration role:** Bound to window/view action that expands content to fullscreen mode.
- **Risks:** Hardcoded fill reduces theme flexibility; detailed path data is harder to hand-edit and verify than primitive shapes.
- **Study notes:** Uses paired opposing corners to communicate expansion direction; consistent symbolic style with other action icons.

### `view-restore-symbolic.svg`
- **Purpose:** 16x16 symbolic icon indicating “restore from fullscreen” (exit/maximize restore).
- **Important symbols/config:** `<g fill="#2e3436">` with two `<path>` elements showing inward/opposed directional cues relative to fullscreen icon.
- **Dependencies:** Same GTK SVG/icon rendering path.
- **Integration role:** Companion state/action icon to `view-fullscreen-symbolic.svg`, likely toggled based on window state.
- **Risks:** Color is fixed; icon meaning can be ambiguous without context if paired action logic/state is incorrect.
- **Study notes:** Designed as semantic inverse of fullscreen icon; keeping both files stylistically synchronized is important for UX clarity.

