# Research: sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_background.bmp

Source group: `group-018448-a2f2c5bcc8ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_31px.bmp`
- **Purpose:** Raster atlas for blue theme radio buttons (31px set), likely multiple stacked control states.
- **Key symbols/config:** BMP header indicates ~31px width and tall strip; 32-bit image data with alpha-like channels.
- **Dependencies & integration:** Used by Wine `aero.msstyles` bitmap resource path for classic bitmap-driven theme rendering.
- **Risks / study notes:** Binary-only editing is fragile; easiest safe workflow is edit SVG source and regenerate/verify BMP parity.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_31px.svg`
- **Purpose:** Vector source for 31px radio-button state strip.
- **Key symbols/config:** `id="bitmap:31-32"`, `width="31"`, `height="248"` (8 stacked 31px slots). Uses circles and fills for unchecked/checked + hover/pressed-like blue variants (`#3096fa`, `#2979ff`, gray `#aeaeae`).
- **Dependencies & integration:** Drives themed radio-button visuals in Aero style; expected to correspond 1:1 with BMP atlas layout.
- **Risks / study notes:** State order is encoded by vertical position; changing slot order breaks runtime state mapping.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_background.bmp`
- **Purpose:** Tiny raster tile for rebar background.
- **Key symbols/config:** Header suggests 3x25, 24-bit BMP; mostly flat color.
- **Dependencies & integration:** Used as a repeated/9-slice-like bitmap in rebar surface painting.
- **Risks / study notes:** Even 1px color drift is visible due to repetition over large toolbar areas.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_background.svg`
- **Purpose:** Vector source of rebar background tile.
- **Key symbols/config:** `id="bitmap:3-24"`, single white `rect` covering full canvas.
- **Dependencies & integration:** Base background layer for rebar controls in blue theme.
- **Risks / study notes:** Any non-neutral fill can tint broad UI chrome unexpectedly.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_background.bmp`
- **Purpose:** Raster background atlas for chevron host/button in rebar.
- **Key symbols/config:** 19x69, 32-bit BMP strip (multiple vertical states).
- **Dependencies & integration:** Rendered behind chevron glyph icons.
- **Risks / study notes:** Must align with glyph atlas sizing/state order.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_background.svg`
- **Purpose:** Vector source for chevron button backgrounds.
- **Key symbols/config:** `id="bitmap:19-32"`, two rounded `rect`s with blue outline variants (`#3096fa`, `#2979ff`) on near-white fill.
- **Dependencies & integration:** Supplies hover/pressed-like background states for rebar overflow chevron control.
- **Risks / study notes:** Rounded-corner radii (`rx/ry`) and stroke widths must remain consistent with BMP export to avoid fringe artifacts.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_10px.bmp`
- **Purpose:** Raster 10px chevron glyph atlas (small rebar size).
- **Key symbols/config:** 10x27, 32-bit strip; likely normal/hot/pressed stacked.
- **Dependencies & integration:** Overlaid on chevron backgrounds.
- **Risks / study notes:** Tiny glyphs are sensitive to antialiasing; export settings can blur shape.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_10px.svg`
- **Purpose:** Vector chevron glyphs for 10px set.
- **Key symbols/config:** `id="bitmap:10-32"`, three groups: gray (`#aeaeae`), light blue (`#3096fa`), dark blue (`#2979ff`), each drawn as paired diagonal paths.
- **Dependencies & integration:** Color/state-coded icon strip mapped by vertical slot.
- **Risks / study notes:** `transform` scale factors (`.75003`, `.75`) are deliberate; changing may alter perceived stroke weight.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_13px.bmp`
- **Purpose:** Raster chevron glyph atlas for 13px control size.
- **Key symbols/config:** 13x33, 32-bit.
- **Dependencies & integration:** Mid-size rebar chevron icon for DPI/metric variants.
- **Risks / study notes:** Must stay visually proportional with 10/15/20/25/30/40px families.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_13px.svg`
- **Purpose:** Vector source for 13px chevron glyph states.
- **Key symbols/config:** `id="bitmap:13-32"`, same 3-color state model, with translated middle group for stacked layout.
- **Dependencies & integration:** One member of the size ladder used by theme part-size selection.
- **Risks / study notes:** Keep geometry scaling coherent with neighboring sizes to avoid “jumping” icon design across DPI.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_15px.bmp`
- **Purpose:** Raster glyph atlas for 15px chevron.
- **Key symbols/config:** 15x42, 32-bit.
- **Dependencies & integration:** Used when theme metrics request 15px glyph frame.
- **Risks / study notes:** Vertical slot spacing must match SVG strip segmentation.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_15px.svg`
- **Purpose:** Vector 15px chevron state strip.
- **Key symbols/config:** `id="bitmap:15-32"`, gray/light-blue/dark-blue sets, with Y-scale transforms for larger optical size.
- **Dependencies & integration:** Pairs with corresponding chevron background state strip.
- **Risks / study notes:** Mixed transform scales (`1.2501`, `1.25`) are close but not identical; accidental normalization can subtly shift output.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_20px.bmp`
- **Purpose:** Raster chevron glyph atlas for 20px set.
- **Key symbols/config:** 20x54, 32-bit.
- **Dependencies & integration:** Larger UI metrics/DPI option in same glyph family.
- **Risks / study notes:** Alias artifacts become more visible at larger icon sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_20px.svg`
- **Purpose:** Vector 20px chevron glyph strip.
- **Key symbols/config:** `id="bitmap:20-32"`, 3 state colors with stronger vertical scale transforms (`1.5001`, `1.5`).
- **Dependencies & integration:** State and size mapping parallel to smaller glyph files.
- **Risks / study notes:** Keep color tokens consistent with whole blue theme for state semantics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_25px.bmp`
- **Purpose:** Raster 25px chevron glyph atlas.
- **Key symbols/config:** 25x66, 32-bit.
- **Dependencies & integration:** High-size/DPI chevron icon asset.
- **Risks / study notes:** Large atlas files are easy to desync from SVG during manual updates.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_25px.svg`
- **Purpose:** Vector source for 25px chevron glyphs.
- **Key symbols/config:** `id="bitmap:25-32"`, 3 state groups; heavier geometry and `1.75` Y scaling.
- **Dependencies & integration:** Part of same chevron glyph family and state ordering.
- **Risks / study notes:** More aggressive transforms increase risk of rasterization mismatch between toolchains.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_30px.bmp`
- **Purpose:** Raster 30px chevron glyph atlas.
- **Key symbols/config:** 30x81, 32-bit.
- **Dependencies & integration:** Used by larger theme metrics.
- **Risks / study notes:** Verify atlas slicing boundaries because height no longer simple `3 * size` due to padding/state layout.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_30px.svg`
- **Purpose:** Vector 30px chevron strip.
- **Key symbols/config:** `id="bitmap:30-32"`, 3 color states; transforms include `2.0001` and `1.75`, final group uses slightly different path dimensions.
- **Dependencies & integration:** Same role as other size variants, with larger optical tuning.
- **Risks / study notes:** The third state differs structurally (1.2003 path height); this is likely intentional for visual balance.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_40px.bmp`
- **Purpose:** Raster 40px chevron glyph atlas.
- **Key symbols/config:** 40x108, 32-bit.
- **Dependencies & integration:** Largest chevron size in this set.
- **Risks / study notes:** Largest files amplify export/tool differences; add visual regression checks when touching.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_glyph_40px.svg`
- **Purpose:** Vector 40px chevron state strip.
- **Key symbols/config:** `id="bitmap:40-32"`, gray + two blue states, large transforms (`2.5001`, `2.1875`).
- **Dependencies & integration:** High-DPI endpoint of chevron glyph family.
- **Risks / study notes:** Non-integer transform factors can produce subpixel blur if renderer differs.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_background.bmp`
- **Purpose:** Raster vertical-chevon background atlas.
- **Key symbols/config:** 19x69, 32-bit; appears identical footprint to non-vertical background.
- **Dependencies & integration:** Used for vertical rebar orientation part mapping.
- **Risks / study notes:** Duplicate asset maintenance risk if one orientation is updated without the other.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_background.svg`
- **Purpose:** Vector vertical chevron background source.
- **Key symbols/config:** Same geometry and colors as horizontal chevron background (`id="bitmap:19-32"`).
- **Dependencies & integration:** Separate file likely exists for explicit part-name lookup, not geometry difference.
- **Risks / study notes:** Keep synchronized with non-vertical counterpart.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_10px.bmp`
- **Purpose:** Raster 10px vertical chevron glyph atlas.
- **Key symbols/config:** 10x27, 32-bit.
- **Dependencies & integration:** Vertical orientation resource key.
- **Risks / study notes:** Appears structurally mirrored/shared with non-vertical asset; duplication risk.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_10px.svg`
- **Purpose:** Vector 10px vertical chevron glyph source.
- **Key symbols/config:** Content matches non-vertical 10px glyph file.
- **Dependencies & integration:** Distinct file path likely for style-part lookup separation.
- **Risks / study notes:** Any edit should typically be mirrored to horizontal twin unless intentionally diverging.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_13px.bmp`
- **Purpose:** Raster 13px vertical chevron glyph atlas.
- **Key symbols/config:** 13x33, 32-bit.
- **Dependencies & integration:** Vertical part variant for 13px metrics.
- **Risks / study notes:** Keep parity with horizontal 13px glyph behavior.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_13px.svg`
- **Purpose:** Vector 13px vertical chevron glyph strip.
- **Key symbols/config:** Same structure/colors as horizontal version.
- **Dependencies & integration:** Separate file for orientation-specific theme resource naming.
- **Risks / study notes:** Duplication increases chance of accidental divergence.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_15px.bmp`
- **Purpose:** Raster 15px vertical chevron glyph atlas.
- **Key symbols/config:** 15x42, 32-bit.
- **Dependencies & integration:** Vertical orientation icon for corresponding metric size.
- **Risks / study notes:** Ensure state order remains aligned with corresponding background strip.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_chevron_vertical_glyph_15px.svg`
- **Purpose:** Vector 15px vertical chevron glyphs.
- **Key symbols/config:** Equivalent to horizontal 15px geometry and color states.
- **Dependencies & integration:** Maintains explicit vertical resource path.
- **Risks / study notes:** Best maintained via shared generation/source template to avoid copy drift.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_gripper_horizontal.bmp`
- **Purpose:** Raster gripper for horizontal rebar.
- **Key symbols/config:** 6x10, 32-bit tiny pattern.
- **Dependencies & integration:** Paints draggable grip indicator.
- **Risks / study notes:** Pixel-level contrast is crucial; tiny edits can remove grip visibility.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_gripper_horizontal.svg`
- **Purpose:** Vector source for horizontal grip mark.
- **Key symbols/config:** `id="bitmap:6-32"`; two narrow vertical bars (`#aeaeae` and `#fff`) for beveled effect.
- **Dependencies & integration:** Rebar drag affordance asset.
- **Risks / study notes:** 1px-equivalent alignment must remain exact to avoid blurry bars.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_gripper_vertical.bmp`
- **Purpose:** Raster gripper for vertical rebar.
- **Key symbols/config:** 10x6, 32-bit.
- **Dependencies & integration:** Vertical drag affordance icon.
- **Risks / study notes:** Not a simple rotation of horizontal glyph; has separate shading motif.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_gripper_vertical.svg`
- **Purpose:** Vector source for vertical gripper.
- **Key symbols/config:** `id="bitmap:10-32"`, two overlapping square blocks (`#2d2d2d` + `#aeaeae`) creating embossed dot.
- **Dependencies & integration:** Vertical orientation grip cue.
- **Risks / study notes:** Dark/gray pairing is subtle; theme contrast changes can make it vanish on dark surfaces.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_splitter.bmp`
- **Purpose:** Raster splitter marker for rebar.
- **Key symbols/config:** 3x9, 32-bit with alpha-heavy micro-geometry.
- **Dependencies & integration:** Divider between rebar bands/items.
- **Risks / study notes:** Heavy reliance on translucency; BMP alpha export correctness is critical.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_splitter.svg`
- **Purpose:** Vector splitter source.
- **Key symbols/config:** `id="bitmap:3-32"`; layered tiny paths with `fill-opacity` (.33/.5/.50196) and grays (`#787878`, `#5a5a5a`) for beveled depth.
- **Dependencies & integration:** Splitter shading token used in rebar composition.
- **Risks / study notes:** Minor opacity changes materially alter 3D illusion.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_splitter_vertical.bmp`
- **Purpose:** Raster vertical splitter asset.
- **Key symbols/config:** 3x9, 32-bit; appears identical dimensions/content class to non-vertical.
- **Dependencies & integration:** Vertical orientation part mapping.
- **Risks / study notes:** Duplication parity risk.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_rebar_splitter_vertical.svg`
- **Purpose:** Vector vertical splitter source.
- **Key symbols/config:** Same geometry/opacities/colors as non-vertical splitter.
- **Dependencies & integration:** Separate filename likely exists for distinct themed part key.
- **Risks / study notes:** Keep both splitter files synchronized unless orientation-specific tweak is required.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_13px.bmp`
- **Purpose:** Raster atlas of scrollbar arrow glyphs at 13px base size.
- **Key symbols/config:** 13x260, 32-bit; very tall strip implies many directional/state frames.
- **Dependencies & integration:** Scrollbar button arrows (up/down/left/right across normal/hot/pressed/disabled variants).
- **Risks / study notes:** Atlas indexing errors cause wrong arrow/state display; binary editing is impractical.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_13px.svg`
- **Purpose:** Vector master atlas for 13px scrollbar arrows.
- **Key symbols/config:** `id="bitmap:13-32"`, extensive use of transforms and repeated path motifs; fills include default, `#3096fa`, `#fff`, `#aeaeae` for state coloring.
- **Dependencies & integration:** Central state/direction strip consumed by theme engine via fixed frame ordering.
- **Risks / study notes:** Complex multi-state packing; safest edits are localized and followed by visual matrix checks across all directions/states.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_16px.bmp`
- **Purpose:** Raster atlas for 16px scrollbar arrow family.
- **Key symbols/config:** 16x320, 32-bit; expanded state atlas compared with 13px.
- **Dependencies & integration:** Used when control metrics choose 16px arrow buttons.
- **Risks / study notes:** Large binary payload; ensure regeneration path is deterministic.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_16px.svg`
- **Purpose:** Vector 16px scrollbar arrow atlas.
- **Key symbols/config:** `id="bitmap:16-32"`, repeated grouped motifs for all orientations and states; state colors mirror smaller set.
- **Dependencies & integration:** Size-specific sibling of 13/20/26px atlases with same semantic frame ordering.
- **Risks / study notes:** Multiple mirrored/translated groups increase accidental partial-edit risk.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_20px.bmp`
- **Purpose:** Raster atlas for 20px scrollbar arrow states.
- **Key symbols/config:** 20x400, 32-bit.
- **Dependencies & integration:** Selected for larger scrollbar metrics / DPI variants.
- **Risks / study notes:** Height suggests many frames; off-by-one frame slicing bugs are plausible during tooling changes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_20px.svg`
- **Purpose:** Vector 20px scrollbar-arrow master strip.
- **Key symbols/config:** `id="bitmap:20-32"`; groups contain up/down/left/right arrows with normal/hot/pressed/disabled-like fills, plus mirrored transforms.
- **Dependencies & integration:** Keeps behavioral parity with 13px/16px sets while scaling geometry.
- **Risks / study notes:** Mixed stroke-widths and transforms require careful renderer consistency checks.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_26px.bmp`
- **Purpose:** Raster atlas for largest provided scrollbar arrows (26px family).
- **Key symbols/config:** 26x520, 32-bit.
- **Dependencies & integration:** High-size/DPI scrollbar arrow resource strip.
- **Risks / study notes:** Biggest atlas in set; most sensitive to conversion/tool regressions and file-size churn.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_26px.svg`
- **Purpose:** Vector source for 26px scrollbar arrow states/directions.
- **Key symbols/config:** `id="bitmap:26-32"`, dense transform-based packing, consistent blue/white/gray state palette, directional variants via rotations/mirroring/translations.
- **Dependencies & integration:** Top-end size sibling in same multi-size arrow system.
- **Risks / study notes:** High complexity and duplication make this a prime candidate for scripted generation or shared template-driven maintenance.

