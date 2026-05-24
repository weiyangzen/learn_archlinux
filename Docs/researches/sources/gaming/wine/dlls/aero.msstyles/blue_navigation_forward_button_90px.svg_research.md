# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_90px.svg

Source group: `group-018446-a3afcebdbbf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_90px.bmp`
- **Purpose**: Raster asset for a 90px “forward navigation” button in the Aero msstyles set.
- **Important symbols/configuration**: BMP signature `BM`; DIB header size appears `0x7C` (BITMAPV5HEADER); 32-bit pixels; compression mode value `3` (bitfields); `BGRs` colorspace marker present.
- **Dependencies**: Consumed by Wine’s msstyles/theme rendering path; functionally paired with the sibling SVG source.
- **Integration role**: Likely the baked runtime bitmap used by the style resource, while SVG is editable source.
- **Risks**: Binary-only edits are brittle; BMP/SVG divergence can cause visual mismatch between source and shipped resource.
- **Study notes**: Treat this as generated or export output; confirm dimensions/state slicing against the SVG before modifying.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_90px.svg`
- **Purpose**: Vector source for the forward button glyph set.
- **Important symbols/configuration**: `id="bitmap:90-32"`, `width="90"`, `height="360"` (implies stacked frames). Uses one standalone gray arrow path plus a mirrored group (`matrix(-1.2581 0 0 1 25.05 0)`) with state-colored arrows: `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies**: Paired BMP export; rendered through msstyles resource pipeline.
- **Integration role**: Defines per-state icon geometry/colors for the 90px navigation forward control.
- **Risks**: Fractional transforms can introduce subpixel anti-alias shifts in raster export; state order must stay consistent with msstyles expectations.
- **Study notes**: The 4-frame vertical layout is the key structural contract; preserve frame ordering when editing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_13px.bmp`
- **Purpose**: Rasterized 13px navigation menu button asset.
- **Important symbols/configuration**: BMP `BM`, 32-bit, bitfields compression (`3`), `BGRs` colorspace tag.
- **Dependencies**: Theme engine bitmap loader; sibling SVG as editable source.
- **Integration role**: Runtime bitmap for small-size menu-chevron indicator.
- **Risks**: Easy to desync from SVG variant; small-size glyphs are sensitive to 1px shifts.
- **Study notes**: Validate frame slicing and sharpness after any export changes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_13px.svg`
- **Purpose**: Vector source for 13px menu button chevrons.
- **Important symbols/configuration**: `id="bitmap:13-32"`, `width="13"`, `height="108"` (stacked states). Top pair of dark paths plus nested transformed group with blue/blue/gray state variants (`#3096fa`, `#2979ff`, `#aeaeae`).
- **Dependencies**: Export path to BMP; style resource consumer.
- **Integration role**: Defines smallest menu-chevron state visuals in this size family.
- **Risks**: Tiny geometry (`~1px stroke-scale`) is prone to blur if transforms/coords drift.
- **Study notes**: This file establishes the pattern repeated by 17/19/26/32 variants.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_17px.bmp`
- **Purpose**: Rasterized 17px menu button state strip.
- **Important symbols/configuration**: BMP v5-like header pattern, 32bpp, bitfields compression, `BGRs`.
- **Dependencies**: msstyles runtime bitmap use; paired SVG source.
- **Integration role**: Medium-small size resource in the menu button size ladder.
- **Risks**: Binary edits are non-reviewable; inconsistent regeneration can break visual parity with nearby sizes.
- **Study notes**: Keep color/state mapping aligned with 13px and larger siblings.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_17px.svg`
- **Purpose**: Vector source for 17px menu button chevrons.
- **Important symbols/configuration**: `id="bitmap:17-32"`, `width="17"`, `height="136"`. Uses scaled outer transform (`matrix(1.2498...)`) and nested state paths with the same blue/blue/gray palette.
- **Dependencies**: BMP export and msstyles consumption.
- **Integration role**: Provides 17px geometry while preserving the shared state visual language.
- **Risks**: Changing scaling factors without coordinate cleanup can produce uneven stroke weight vs other sizes.
- **Study notes**: Size progression is transform-driven, not fully independent redraw.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_19px.bmp`
- **Purpose**: Rasterized 19px menu button resource strip.
- **Important symbols/configuration**: Same BMP family traits (`BM`, 32-bit, compression `3`, `BGRs`).
- **Dependencies**: Theme renderer + sibling SVG definition.
- **Integration role**: Intermediate size between 17px and 26px.
- **Risks**: State-frame misalignment can manifest as wrong visual state at runtime.
- **Study notes**: Verify exported frame boundaries and anti-alias consistency across sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_19px.svg`
- **Purpose**: Vector master for 19px menu button states.
- **Important symbols/configuration**: `id="bitmap:19-32"`, `width="19"`, `height="160"`, outer scale `matrix(1.4999...)`, repeated chevron pairs for multiple states, fills `#3096fa/#2979ff/#aeaeae`.
- **Dependencies**: Export tooling to BMP; msstyles mapping.
- **Integration role**: Extends same state design to a slightly larger target size.
- **Risks**: Fractional scaling and transformed path reuse may cause uneven pixel snapping.
- **Study notes**: Prefer coordinated edits across all size variants to avoid family drift.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_26px.bmp`
- **Purpose**: Rasterized 26px menu button state bitmap.
- **Important symbols/configuration**: BMP with 32bpp + bitfields and `BGRs` colorspace signature pattern.
- **Dependencies**: Style engine bitmap lookup; SVG companion.
- **Integration role**: Large-size menu chevron resource for higher-size controls.
- **Risks**: Raster-only touchups can diverge from vector source and break maintainability.
- **Study notes**: Keep this as generated artifact unless there is a strict reason for binary patching.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_26px.svg`
- **Purpose**: Vector definition for 26px menu button states.
- **Important symbols/configuration**: `id="bitmap:26-32"`, `width="26"`, `height="216"`, outer transform `matrix(1.9999...)`, same state palette and paired-chevron construction.
- **Dependencies**: Export pipeline to BMP; theme resource consumption.
- **Integration role**: Scaled-up member of the consistent menu-button icon set.
- **Risks**: Scaling-only approach can over-thin or over-thicken perceived strokes depending on rasterizer.
- **Study notes**: Check actual rendered output in Wine UI, not only SVG view.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_32px.bmp`
- **Purpose**: Rasterized 32px menu button asset (largest in this group).
- **Important symbols/configuration**: BMP container with 32-bit/bitfields + `BGRs`; binary frame strip likely contains multiple vertical states.
- **Dependencies**: Loaded by msstyles runtime path; generated from paired SVG.
- **Integration role**: High-size endpoint of the menu-chevron asset family.
- **Risks**: Larger size magnifies inconsistencies in edge smoothing and state-color fidelity.
- **Study notes**: If regenerated, compare all states against 26px/19px for visual continuity.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_32px.svg`
- **Purpose**: Vector source for 32px menu button states.
- **Important symbols/configuration**: `id="bitmap:32-32"`, `width="32"`, `height="268"`, outer scale `matrix(2.4999...)`; repeated state chevrons with fills `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies**: Raster export to BMP and msstyles theme mapping.
- **Integration role**: Largest vector template in the menu button scaling series.
- **Risks**: Complex stacked-state sheet; accidental path/state reorder can map wrong color to interaction state.
- **Study notes**: This and the other size SVGs appear systematically derived; batch-safe edits are preferable to one-off manual tweaks.

