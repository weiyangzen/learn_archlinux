# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_small_caption_sizing_template.svg

Source group: `group-018467-170c34e28cc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_23px.svg`
- **Purpose:** Vector source for a 23px “restore window” caption-button glyph strip.
- **Important symbols/config:** `id="bitmap:23-32"`, canvas `23x184` (8 stacked 23px slices), repeated rectangle geometry, colors `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies:** Pure SVG primitives; relies on paired `.bmp`/resource pipeline to become runtime theme assets.
- **Integration role, risks, study notes:** Supplies one size tier of restore glyph states; risk is SVG/BMP drift and off-by-1 pixel edits in tiny geometry.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_26px.bmp`
- **Purpose:** Compiled bitmap asset for the 26px restore-button glyph strip.
- **Important symbols/config:** BMP header indicates 32-bpp style asset and large vertical strip layout matching multi-state button frames.
- **Dependencies:** Consumed by Wine theme resources; logically paired with `blue_window_restore_button_glyph_26px.svg`.
- **Integration role, risks, study notes:** Runtime-ready artifact; binary format is hard to review/merge, so SVG is safer for edits and BMP should be regenerated/validated.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_26px.svg`
- **Purpose:** Vector definition of restore glyphs at 26px width.
- **Important symbols/config:** `id="bitmap:26-32"`, `26x208` strip (8 stacked states), same color-state palette as other restore glyph sizes.
- **Dependencies:** SVG rect primitives plus transformation (`scale(-1,1)`) for mirrored top/side strokes.
- **Integration role, risks, study notes:** Middle size tier for DPI/scaling; maintain geometric ratios with 23/32/39/52 variants to avoid inconsistent button appearance.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_32px.bmp`
- **Purpose:** 32px restore glyph strip in BMP form.
- **Important symbols/config:** Binary resource; dimensions/bit depth align with high-color msstyles bitmap usage.
- **Dependencies:** Paired with `blue_window_restore_button_glyph_32px.svg`; loaded by theme resources, not code logic.
- **Integration role, risks, study notes:** Used directly at runtime; avoid manual hex edits, and verify frame count/ordering after regeneration.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_32px.svg`
- **Purpose:** Vector source for 32px restore button glyph states.
- **Important symbols/config:** `id="bitmap:32-32"`, `32x256` canvas (8 frames), color-coded state rows (`#aeaeae` neutral, blue shades for active/hover-like states).
- **Dependencies:** Standalone SVG geometry, paired BMP output.
- **Integration role, risks, study notes:** Core “normal-size” restore glyph tier; tiny stroke-width changes can blur at rasterization boundaries.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_39px.bmp`
- **Purpose:** BMP raster asset for 39px restore glyph strip.
- **Important symbols/config:** Binary bitmap, multi-frame vertical atlas format.
- **Dependencies:** Generated/maintained alongside `blue_window_restore_button_glyph_39px.svg`.
- **Integration role, risks, study notes:** High-DPI asset tier; binary diff noise makes regression review difficult without visual comparison tooling.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_39px.svg`
- **Purpose:** SVG source of 39px restore glyph strip.
- **Important symbols/config:** `id="bitmap:39-32"`, `39x312` (8 stacked frames), thicker stroke widths scaled from smaller variants.
- **Dependencies:** Uses mirrored rect components and consistent state colors with other sizes.
- **Integration role, risks, study notes:** Keeps visual consistency at larger caption scale; ensure per-frame spacing remains exact multiples of frame height.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_52px.bmp`
- **Purpose:** Largest restore glyph strip in BMP format (52px tier).
- **Important symbols/config:** 32-bpp-like binary DIB payload, tall vertical strip with repeated frame blocks.
- **Dependencies:** Paired with `blue_window_restore_button_glyph_52px.svg`.
- **Integration role, risks, study notes:** Used for very large scaling; highest risk is stale BMP when SVG edits are made.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_52px.svg`
- **Purpose:** Vector source for 52px restore glyph atlas.
- **Important symbols/config:** `id="bitmap:52-32"`, `52x416` (8 frames), scaled-up geometry and same neutral/blue color scheme.
- **Dependencies:** SVG primitives; conversion pipeline outputs BMP resource.
- **Integration role, risks, study notes:** Large-DPI fidelity anchor; keep proportions synchronized with smaller glyph files to avoid cross-scale shape drift.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_caption.bmp`
- **Purpose:** Small-caption border/cap bitmap resource.
- **Important symbols/config:** Very small 24-bpp BMP (`id` pair suggests `-24` class), repeated flat-color lines.
- **Dependencies:** Paired with `blue_window_small_caption.svg`; consumed by caption rendering in msstyles.
- **Integration role, risks, study notes:** Basic frame shading asset; tiny dimensions make 1-pixel mistakes visually significant.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_caption.svg`
- **Purpose:** Vector definition for small-caption border strip.
- **Important symbols/config:** `id="bitmap:5-24"`, `5x38` canvas with two stacked sections; stroke colors `#909090` and `#aeaeae`, white fill.
- **Dependencies:** Simple rect geometry, paired BMP.
- **Integration role, risks, study notes:** Likely active/inactive or top/bottom variants in one strip; verify frame slicing assumptions before modifying height.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_caption_sizing_template.bmp`
- **Purpose:** Bitmap sizing template for small caption frame behavior.
- **Important symbols/config:** 32-bpp BMP with many structured guide-like blocks.
- **Dependencies:** Companion to `blue_window_small_caption_sizing_template.svg`.
- **Integration role, risks, study notes:** Probably defines stretch/sizing regions; editing raw BMP is error-prone and should follow SVG/template semantics.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_caption_sizing_template.svg`
- **Purpose:** Vector sizing template for small caption region layout.
- **Important symbols/config:** `id="bitmap:62-32"`, `62x38`; border/guide rectangles, mirrored right-edge markers via `scale(-1,1)`.
- **Dependencies:** Geometry-only SVG intended for raster export and msstyles sizing logic.
- **Integration role, risks, study notes:** Critical for non-distorted stretching; accidental guide movement can break scaling behavior without obvious compile errors.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_close_button_background.bmp`
- **Purpose:** Small close-button background atlas in BMP form.
- **Important symbols/config:** 32-bpp binary strip with repeated color blocks corresponding to multiple button states.
- **Dependencies:** Paired with `blue_window_small_close_button_background.svg`.
- **Integration role, risks, study notes:** Runtime background asset for close button; binary edits are not maintainable, prefer SVG-driven regeneration.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_close_button_background.svg`
- **Purpose:** Vector state atlas for small close-button backgrounds.
- **Important symbols/config:** `id="bitmap:13-32"`, `13x104` (8 frames); neutral gray + red state colors (`#ff1744`, `#d50000`).
- **Dependencies:** Rect-only SVG, exported to BMP.
- **Integration role, risks, study notes:** Encodes hover/pressed-like red states and neutral states; frame order consistency is critical for state mapping.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_close_button_glyph.bmp`
- **Purpose:** Raster “X” glyph atlas for small close button.
- **Important symbols/config:** 32-bpp BMP with repeated diagonal-cross pixel patterns across stacked states.
- **Dependencies:** Mirrors `blue_window_small_close_button_glyph.svg`.
- **Integration role, risks, study notes:** Foreground icon for close action; corruption or reorder yields wrong colors/states despite valid file structure.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_close_button_glyph.svg`
- **Purpose:** Vector source for small close-button “X” glyph across states.
- **Important symbols/config:** `id="bitmap:7-32"`, `7x56` (8 frames); repeated `path` shape with state fills (`#aeaeae`, `#ff1744`, `#d50000`).
- **Dependencies:** Path geometry and per-state color fills, paired BMP output.
- **Integration role, risks, study notes:** Must align visually with corresponding background atlas; color/ordering mismatch causes inconsistent hover/pressed visuals.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_bottom.bmp`
- **Purpose:** Tiny small-frame bottom edge bitmap.
- **Important symbols/config:** 24-bpp, minimal repeated strip data.
- **Dependencies:** Paired with `blue_window_small_frame_bottom.svg`.
- **Integration role, risks, study notes:** Border shading primitive; because dimensions are tiny, any pixel change is highly visible as seams.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_bottom.svg`
- **Purpose:** Vector source for small-frame bottom border strip.
- **Important symbols/config:** `id="bitmap:5-24"`, `5x6`; two stacked rows with `#909090` and `#aeaeae` stroke accents plus white fill.
- **Dependencies:** Simple rects; exported to BMP for runtime use.
- **Integration role, risks, study notes:** Likely top/bottom or active/inactive row pair; keep row heights exact to prevent off-by-one rendering seams.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_left.bmp`
- **Purpose:** Left-side small-frame edge bitmap.
- **Important symbols/config:** 24-bpp, very small `3x2` raster.
- **Dependencies:** Counterpart to `blue_window_small_frame_left.svg`.
- **Integration role, risks, study notes:** Single-pixel edge shading source; even minor corruption can produce visible border artifacts.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_left.svg`
- **Purpose:** Vector definition of left small-frame edge.
- **Important symbols/config:** `id="bitmap:3-24"`, `3x2`; one dark pixel column (`#909090`), one lighter (`#aeaeae`), white content area.
- **Dependencies:** Standalone SVG rects, paired BMP output.
- **Integration role, risks, study notes:** Forms left border gradient/shadow cue; must stay consistent with right-edge mirror asset.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_right.bmp`
- **Purpose:** Right-side small-frame edge bitmap.
- **Important symbols/config:** 24-bpp miniature raster mirroring left edge data pattern.
- **Dependencies:** Paired with `blue_window_small_frame_right.svg`.
- **Integration role, risks, study notes:** Border complement for left edge; asymmetry bugs often come from updating only one side.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_window_small_frame_right.svg`
- **Purpose:** Vector source for right small-frame edge.
- **Important symbols/config:** `id="bitmap:3-24"`, uses `transform="scale(-1,1)"` to mirror left-edge geometry/colors.
- **Dependencies:** Rect primitives and mirrored transforms.
- **Integration role, risks, study notes:** Ensures symmetric border styling; mirrored coordinates are easy to mis-edit, so validate visually after changes.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/resources.h`
- **Purpose:** Resource ID definitions for theme strings (color/size display names and tooltips).
- **Important symbols/config:** `IDS_COLOR_DISPLAY_NAME_BLUE 1000`, `IDS_COLOR_TOOLTIP_BLUE 2000`, `IDS_SIZE_DISPLAY_NAME_NORMAL 3000`, `IDS_SIZE_TOOLTIP_NORMAL 4000`; includes `<winnt.h>`.
- **Dependencies:** Referenced by RC/resource scripts and localized string tables in the same msstyles DLL build flow.
- **Integration role, risks, study notes:** Numeric ID stability matters for lookup; collisions or renumbering can silently map wrong text in UI/resource loading.

