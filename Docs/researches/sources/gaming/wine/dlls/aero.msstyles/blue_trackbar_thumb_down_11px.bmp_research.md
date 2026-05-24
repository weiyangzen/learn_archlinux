# Research: sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_11px.bmp

Source group: `group-018459-320d62c6cc8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_36px.svg`
- **Purpose:** Vector source for a 36px tooltip close glyph strip (3 visual states).
- **Important symbols/config:** `id="bitmap:36-32"`, `width="36" height="108"`; one `<g>` scale transform; 3 repeated `path` crosses with fills `#aeaeae` (normal), `#ff1744` (hot), `#d50000` (pressed).
- **Dependencies:** SVG renderer/rasterizer in the asset pipeline; Wine `aero.msstyles` resource mapping via bitmap id/size conventions.
- **Integration role:** Canonical editable source used to produce theme bitmap resources.
- **Risks / study notes:** State order is positional (top→bottom); any geometry or stripe-height drift can mis-map interaction states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_40px.bmp`
- **Purpose:** Rasterized close-button strip for 40px variant, used at runtime.
- **Important symbols/config:** BMP container (`BM`), high-color with alpha-style layout (theme sprite strip); binary blob not human-diffable.
- **Dependencies:** Loaded directly by style/resource consumers in Wine.
- **Integration role:** Runtime counterpart of `blue_tooltip_close_40px.svg`.
- **Risks / study notes:** Easy to desync from SVG source; review with image tools, not text diff.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_40px.svg`
- **Purpose:** Editable vector for 40px close glyph strip.
- **Important symbols/config:** `id="bitmap:40-32"`, `width="40" height="120"`; 3 `path` icons with same normal/hot/pressed color pattern as 36px.
- **Dependencies:** Same SVG→BMP pipeline assumptions as other aero assets.
- **Integration role:** Master design for 40px close-state sprite.
- **Risks / study notes:** Consistency with 36px/other sizes matters for visual parity and state semantics.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_standard.bmp`
- **Purpose:** Raster tooltip background/border tile (standard variant).
- **Important symbols/config:** BMP binary; appears to be a simple rectangular style patch.
- **Dependencies:** Theme engine consuming BMP sprite/patch resources.
- **Integration role:** Runtime texture/tile paired with standard tooltip SVG.
- **Risks / study notes:** Binary-only edits are brittle; preserve exact dimensions for 9-slice/tile expectations.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_standard.svg`
- **Purpose:** Vector definition of standard tooltip body.
- **Important symbols/config:** `id="bitmap:9-24"`, `rect` with white fill and gray stroke (`#aeaeae`), thin border.
- **Dependencies:** SVG export workflow and msstyles bitmap slot mapping.
- **Integration role:** Source asset for neutral tooltip panel visuals.
- **Risks / study notes:** Border thickness and inset (`x/y=.13229`) likely tuned to pixel alignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_17px.bmp`
- **Purpose:** 17px tooltip “wrench” icon/button runtime sprite strip.
- **Important symbols/config:** BMP sprite with multi-state frames encoded vertically.
- **Dependencies:** Runtime style loader; external image tools for inspection.
- **Integration role:** Raster pair of `blue_tooltip_wrench_17px.svg`.
- **Risks / study notes:** Hard to verify state order in raw bytes; keep SVG as source of truth.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_17px.svg`
- **Purpose:** Vector source for 17px wrench tooltip control with 3 states.
- **Important symbols/config:** `id="bitmap:17-32"`, 3 repeated wrench paths (gray `#aeaeae`, hover `#3096fa`, pressed `#2979ff`), plus rounded white panel/stroke geometry.
- **Dependencies:** Transform stack (`translate`, nested `matrix`) and stroke widths for pixel fit.
- **Integration role:** Defines both icon and its framed container in state strip form.
- **Risks / study notes:** Multiple nested transforms increase risk of subpixel blur if edited carelessly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_21px.bmp`
- **Purpose:** 21px runtime raster for tooltip wrench states.
- **Important symbols/config:** BMP multi-state sprite; scaled variant of 17px family.
- **Dependencies:** Theme resource loader.
- **Integration role:** Runtime asset corresponding to 21px SVG source.
- **Risks / study notes:** Size-family consistency is critical; avoid manual binary patching.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_21px.svg`
- **Purpose:** 21px vector wrench state strip.
- **Important symbols/config:** `id="bitmap:21-32"`, enlarged rounded container + 3 wrench paths in gray/light-blue/blue.
- **Dependencies:** Matrix scaling controls corner radii and stroke thickness.
- **Integration role:** Size-specific authored source for medium tooltip wrench control.
- **Risks / study notes:** Maintain proportional scaling from smaller sizes to avoid visual drift.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_26px.bmp`
- **Purpose:** Runtime 26px wrench sprite sheet.
- **Important symbols/config:** BMP encoded multi-state strip, binary-only representation.
- **Dependencies:** msstyles bitmap consumption.
- **Integration role:** Paired runtime artifact for 26px SVG.
- **Risks / study notes:** Binary diffs obscure semantic changes; validate with rendered comparisons.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_26px.svg`
- **Purpose:** 26px vector wrench strip with framed button.
- **Important symbols/config:** `id="bitmap:26-32"`; larger container rect and 3 vertically offset wrench paths.
- **Dependencies:** Nested transforms + fixed color palette (`#aeaeae`, `#3096fa`, `#2979ff`).
- **Integration role:** Authoritative design for 26px wrench resource.
- **Risks / study notes:** State spacing must remain exact for frame indexing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_34px.bmp`
- **Purpose:** Runtime 34px wrench control sprite strip.
- **Important symbols/config:** Binary BMP, likely 32-bit with alpha-like channel usage.
- **Dependencies:** Theme loader and style metric table.
- **Integration role:** Deployed raster generated from 34px SVG.
- **Risks / study notes:** Large sprite increases chance of accidental compression/artifacting if regenerated differently.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_34px.svg`
- **Purpose:** 34px scalable source for wrench control states.
- **Important symbols/config:** `id="bitmap:34-32"`; sizable rounded backdrop and 3 wrench glyph states.
- **Dependencies:** Coordinate precision and transform chain for crisp edges.
- **Integration role:** Defines high-DPI/large-size tooltip wrench visuals.
- **Risks / study notes:** Check stroke scaling, as constant stroke widths can look too thin/thick across sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_42px.bmp`
- **Purpose:** Runtime 42px wrench sprite strip.
- **Important symbols/config:** BMP binary multi-frame asset.
- **Dependencies:** msstyles resource lookup.
- **Integration role:** Runtime counterpart of 42px SVG source.
- **Risks / study notes:** Ensure regeneration preserves exact canvas/frame dimensions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_42px.svg`
- **Purpose:** 42px vector wrench state strip.
- **Important symbols/config:** `id="bitmap:42-32"`; very large rounded box and 3 colored wrench paths.
- **Dependencies:** Transform scaling (`matrix(2.0522...)`) and precise path reuse.
- **Integration role:** Large-size authored source in wrench family.
- **Risks / study notes:** Large scale can expose aliasing if rasterization settings differ between toolchains.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_51px.bmp`
- **Purpose:** Runtime 51px wrench sprite strip.
- **Important symbols/config:** BMP binary, multi-state layout.
- **Dependencies:** Theme subsystem bitmap decoder.
- **Integration role:** Rasterized deployment artifact for 51px SVG.
- **Risks / study notes:** File is very large; text-level review is ineffective.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_51px.svg`
- **Purpose:** 51px vector source for wrench control states.
- **Important symbols/config:** `id="bitmap:51-32"`; thicker outer stroke (`stroke-width=".52917"` on outer rect), three icon states.
- **Dependencies:** Consistent state stacking and color mapping.
- **Integration role:** Authoritative large-size design asset.
- **Risks / study notes:** Outer stroke differs from smaller files; verify intentional visual weight.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_68px.bmp`
- **Purpose:** Runtime 68px wrench sprite strip (largest in this set).
- **Important symbols/config:** Very large BMP binary sprite with multiple state frames.
- **Dependencies:** Resource loader and memory budget for theme assets.
- **Integration role:** Final raster for max-size wrench visuals.
- **Risks / study notes:** Biggest risk is accidental mismatch with SVG or frame offsets due to large dimensions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_wrench_68px.svg`
- **Purpose:** 68px vector source for wrench control strip.
- **Important symbols/config:** `id="bitmap:68-32"`; largest scaled container and 3 state-colored wrench paths.
- **Dependencies:** Deep transform scaling and precise stroke tuning.
- **Integration role:** Top-end size master in the wrench asset family.
- **Risks / study notes:** Verify geometric centering after any edits; minor coordinate drift is noticeable at this size.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_slider_track.bmp`
- **Purpose:** Runtime raster of the slider track segment.
- **Important symbols/config:** Small BMP tile-like patch (track body and border tones).
- **Dependencies:** Trackbar skinning code that tiles/stretches this bitmap.
- **Integration role:** Paints neutral track background in blue theme.
- **Risks / study notes:** Tiny assets are sensitive to off-by-one scaling artifacts.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_slider_track.svg`
- **Purpose:** Vector source for trackbar track patch.
- **Important symbols/config:** `id="bitmap:7-24"`; single `rect`, white fill and gray border (`#aeaeae`).
- **Dependencies:** SVG export and pixel snapping.
- **Integration role:** Source for minimalistic track visuals.
- **Risks / study notes:** Border thickness drives perceived sharpness; keep aligned to pixel grid.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_11px.bmp`
- **Purpose:** Runtime 11px “thumb down” (pressed) trackbar handle strip.
- **Important symbols/config:** BMP with stacked frames/states; includes both blue active and white/outlined variants.
- **Dependencies:** Trackbar state machine expecting fixed frame order.
- **Integration role:** Interactive handle visuals at small size.
- **Risks / study notes:** Raw-byte edits are unsafe; validate state mapping visually.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_11px.svg`
- **Purpose:** Editable 11px thumb-down sprite strip.
- **Important symbols/config:** `id="bitmap:11-32"`, arrow/pentagon-like handle paths; center frame filled `#2979ff`; other frames white with strokes `#3096fa`/`#aeaeae`.
- **Dependencies:** Exact vertical spacing of frame blocks.
- **Integration role:** Defines normal/hover/pressed/disabled-like thumb states.
- **Risks / study notes:** Mixed stroke colors imply semantic state coding; do not reorder path groups.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_15px.bmp`
- **Purpose:** Runtime 15px thumb-down sprite strip.
- **Important symbols/config:** Larger BMP multi-frame variant of 11px family.
- **Dependencies:** Same trackbar skin loader/state indexing.
- **Integration role:** Medium-small handle raster.
- **Risks / study notes:** Must stay visually proportional to 11/17/22/28px variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_15px.svg`
- **Purpose:** 15px vector thumb-down strip.
- **Important symbols/config:** `id="bitmap:15-32"`; top white outlined handle, mid blue filled pressed frame, additional white/light-blue states.
- **Dependencies:** Uniform stroke width and frame spacing.
- **Integration role:** Source for 15px interaction-state handle.
- **Risks / study notes:** Central blue frame is likely “down/active”; state order must match consumer expectations.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_17px.bmp`
- **Purpose:** Runtime 17px thumb-down sprite strip.
- **Important symbols/config:** Binary BMP with dense multi-state rows.
- **Dependencies:** Trackbar UI theme renderer.
- **Integration role:** Size-specific runtime handle resource.
- **Risks / study notes:** Large binary diff noise; prefer regenerating from SVG.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_17px.svg`
- **Purpose:** 17px vector thumb-down strip.
- **Important symbols/config:** `id="bitmap:17-32"`; primary path set plus translated group containing additional states; blue pressed frame plus white outlined variants.
- **Dependencies:** Group translation (`translate(4.3679 10.716)`) used to place lower state frames.
- **Integration role:** Mid-size authored source for thumb-down control.
- **Risks / study notes:** Relative transforms make manual edits error-prone; keep anchor coordinates consistent.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_22px.bmp`
- **Purpose:** Runtime 22px thumb-down sprite strip.
- **Important symbols/config:** BMP multi-state strip, larger geometry and many scanlines.
- **Dependencies:** Trackbar control skinning.
- **Integration role:** High-size runtime handle graphics.
- **Risks / study notes:** Very large binary; rendering checks are mandatory after regeneration.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_22px.svg`
- **Purpose:** 22px vector source for thumb-down states.
- **Important symbols/config:** `id="bitmap:22-32"`; heavier border (`stroke-width=".52917"` for outline states), central blue pressed frame, translated group for additional states.
- **Dependencies:** Precise state stripe heights and consistent polygon shape.
- **Integration role:** Authoritative 22px state sprite definition.
- **Risks / study notes:** Thicker stroke at this size may intentionally preserve perceived weight; avoid auto-normalizing widths.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_28px.bmp`
- **Purpose:** Runtime 28px thumb-down sprite strip (largest shown for this control).
- **Important symbols/config:** Large BMP binary state strip.
- **Dependencies:** Theme loader + state index mapping.
- **Integration role:** Runtime high-DPI/large handle asset.
- **Risks / study notes:** Biggest desync risk with SVG due to file size/complexity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_28px.svg`
- **Purpose:** 28px vector thumb-down state strip.
- **Important symbols/config:** `id="bitmap:28-32"`; large top outline frame, central blue frame, lower translated white/light-blue/gray outline states.
- **Dependencies:** Shared color semantics (`#2979ff` active, `#3096fa` hover, `#aeaeae` neutral/disabled).
- **Integration role:** Master source for largest thumb-down variant in this subset.
- **Risks / study notes:** Shape and frame cadence should match smaller sizes to avoid inconsistent interaction feedback across DPI.

