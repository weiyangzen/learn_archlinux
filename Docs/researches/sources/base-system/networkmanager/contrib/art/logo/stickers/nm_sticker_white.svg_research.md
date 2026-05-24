# Research: sources/base-system/networkmanager/contrib/art/logo/stickers/nm_sticker_white.svg

Source group: `group-003889-b6570e4f1fef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/contrib/art/logo/stickers/nm_sticker_blue.svg`
- **Purpose**: Blue-themed printable/display sticker asset for NetworkManager branding (hexagonal badge + NetworkManager wordmark/logo).
- **Important symbols/config**:
  - Root canvas: `width="47.889584mm"`, `height="54.9034mm"`, `viewBox="0 0 47.889584 54.9034"`.
  - Two background polygons (`Polygon-1`, `Polygon-1-Copy`) define outer/inner hex shapes.
  - Logo group `g1538` contains two complex paths (`path1534`, `path1536`) for the NM emblem.
  - Text groups (`text1542`, `text1546`) are path outlines for “Network” and “Manager” (not live text).
  - Primary palette here: dark blue `#24446a`, medium blue `#32557d`, white foreground.
- **Dependencies**:
  - Any SVG-capable renderer; no runtime code dependency.
  - Inkscape namespace/metadata (`inkscape:version="0.92.4"`), but not required for rendering.
- **Integration role**:
  - Static art in `contrib/art/logo/stickers`; likely used for collateral, docs, or packaging assets rather than product runtime UI.
- **Risks**:
  - Heavy path-based text/logo is hard to manually edit.
  - Duplication across color variants can cause drift if one variant is updated and others are not.
  - Style still references Montserrat, but glyphs are already converted to paths; future text edits require re-typesetting.
- **Study notes**:
  - Safest edits are color-only (`fill` values) while preserving transforms/path geometry.
  - Keep the shared geometry synchronized with red/white variants.

### `sources/base-system/networkmanager/contrib/art/logo/stickers/nm_sticker_red.svg`
- **Purpose**: Red-themed variant of the same NetworkManager sticker composition.
- **Important symbols/config**:
  - Same canvas/viewBox and structure as blue variant.
  - Same geometry IDs/groups (`Polygon-1`, `Polygon-1-Copy`, `g1538`, `g1548`, `text1542`, `text1546`).
  - Palette swapped to reds: outer `#bb0000`, inner `#cc0000`, emblem accent path `#cc0000`, white text/logo.
- **Dependencies**:
  - Standard SVG renderer; authored in Inkscape with embedded metadata.
- **Integration role**:
  - Alternate brand/campaign color option under sticker assets.
- **Risks**:
  - Manual synchronization burden with other variants.
  - Very similar file content increases chance of inconsistent micro-edits.
- **Study notes**:
  - Treat as palette variant only; geometry changes should be propagated to all sticker files.
  - If automating, derive variants from one master SVG to reduce drift.

### `sources/base-system/networkmanager/contrib/art/logo/stickers/nm_sticker_white.svg`
- **Purpose**: White-centered sticker variant for higher-contrast/light-surface use.
- **Important symbols/config**:
  - Same base dimensions and layer/transform hierarchy as other two.
  - Outer hex uses blue (`#32557d`), inner hex is white.
  - Emblem uses blue + white; text group fill is black (`#000000`) for readability on white center.
  - Text remains path outlines (`path16`…`path43`) under `text1542`/`text1546`.
- **Dependencies**:
  - Standard SVG rendering stack; Inkscape metadata present.
- **Integration role**:
  - Provides a light-background readable sticker option while preserving shared NM mark geometry.
- **Risks**:
  - Contrast assumptions depend on intended print/display surface.
  - Same maintainability/duplication issues as blue/red variants.
- **Study notes**:
  - This variant differs not just in background color but also text color strategy (black text).
  - For refactors, centralize shared path geometry and vary only fills per theme.

