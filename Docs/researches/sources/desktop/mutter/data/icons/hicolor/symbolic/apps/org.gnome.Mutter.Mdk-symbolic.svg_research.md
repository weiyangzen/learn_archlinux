# Research: sources/desktop/mutter/data/icons/hicolor/symbolic/apps/org.gnome.Mutter.Mdk-symbolic.svg

Source group: `group-011562-b23e078180d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/data/icons/hicolor/symbolic/apps/org.gnome.Mutter.Mdk-symbolic.svg`

**Purpose**
- Defines a 16x16 symbolic app icon asset for `org.gnome.Mutter.Mdk` within Mutter’s icon resources.
- Visual appears to represent stacked/overlapping window surfaces (fits Mutter/window-manager domain).

**Important symbols/configuration**
- Root `<svg>`: `width="16px"`, `height="16px"`, `viewBox="0 0 16 16"` (small symbolic icon sizing).
- Single `<g fill="#77767b">` group sets a uniform gray symbolic color.
- Two `<path>` elements:
  - First path draws a secondary/offset rounded-rect panel.
  - Second path draws the primary panel plus inner cutout/border effect.

**Dependencies**
- No code/runtime logic dependencies; pure static SVG.
- Consumed by icon-theme/resource loading in GNOME/Mutter packaging and desktop icon lookup conventions.

**Integration role**
- Located under `.../hicolor/symbolic/apps/`, so it participates as an app icon in symbolic theme contexts (launcher, app grid, shell UI surfaces using symbolic variants).
- Filename follows desktop ID mapping pattern (`org.gnome.Mutter.Mdk-symbolic.svg`), enabling lookup by app ID.

**Risks / maintenance concerns**
- Hardcoded fill (`#77767b`) may limit theme adaptability if runtime recoloring expects `currentColor`/symbolic conventions.
- Tiny 16px geometry means minor path edits can quickly hurt legibility or pixel alignment.
- No metadata/comments; intent of shape layers must be inferred visually.

**Study notes**
- Compare against other GNOME symbolic icons to confirm whether hardcoded fill is standard in this subtree.
- If theme-dynamic recoloring is desired, evaluate replacing fixed fill with symbolic-friendly color semantics used elsewhere in project.

