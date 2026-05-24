# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_26px.bmp

Source group: `group-018463-07f0caeb413f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_23px.bmp`
- Purpose: Raster sprite sheet for 23px close-button glyph states in Aero msstyles.
- Important symbols/config: BMP header indicates DIB/BGRA-style bitmap data; filename implies 23px variant and multi-state vertical strip.
- Dependencies: Paired with the matching SVG source and consumed by theme/style resource packaging in Wine.
- Integration role: Runtime bitmap asset used where msstyles expects raster resources.
- Risks: Binary is hard to diff/review; accidental pixel or alpha damage is easy and not obvious in text diffs.
- Study notes: Treat as generated/rendered output from the SVG; prefer editing SVG then regenerating BMP.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_23px.svg`
- Purpose: Vector master for 23px close-button “X” glyph sprite strip.
- Important symbols/config: `id="bitmap:23-32"`, `width="23"`, `height="184"`; 8 stacked `<path>` entries with fills `#aeaeae`, `#ff1744`, `#d50000` for different interaction states.
- Dependencies: Source for corresponding BMP; depends only on SVG primitives.
- Integration role: Authoritative editable design source for close-button states.
- Risks: State order is positional; reordering paths or changing vertical offsets can map wrong visual to UI state.
- Study notes: State palette suggests normal/inactive gray and hover/pressed red variants, repeated for multiple theme contexts.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_26px.bmp`
- Purpose: Raster sprite sheet for 26px close-button glyph states.
- Important symbols/config: BMP binary with multi-row data; filename indicates 26px scale.
- Dependencies: Derived from/paired with 26px SVG.
- Integration role: Raster theme asset for msstyles consumers.
- Risks: Binary-only edits are opaque; scaling artifacts if not regenerated from vector.
- Study notes: Keep synchronized with 26px SVG state order and colors.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_26px.svg`
- Purpose: Vector master for 26px close-button glyph strip.
- Important symbols/config: `id="bitmap:26-32"`, `width="26"`, `height="208"`; group transform plus 8 `<path>` glyph states in gray/bright red/dark red.
- Dependencies: Paired BMP generation target.
- Integration role: Editable source for 26px close-button state visuals.
- Risks: Transform matrix and coordinates are nontrivial; careless edits can shift all states.
- Study notes: Same semantic state pattern as 23px, with larger geometry.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_32px.bmp`
- Purpose: Raster sprite sheet for 32px close-button states.
- Important symbols/config: Large BMP binary payload consistent with stacked state frames.
- Dependencies: Companion to 32px SVG.
- Integration role: Runtime raster asset for larger window metrics/DPI tiers.
- Risks: Very large binary diff surface; easy to desync from SVG.
- Study notes: Prefer vector-first edits and deterministic raster export.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_32px.svg`
- Purpose: Vector master for 32px close-button state strip.
- Important symbols/config: `id="bitmap:32-32"`, `width="32"`, `height="256"`; transformed group and 8 state paths with gray/red fills.
- Dependencies: Feeds corresponding BMP.
- Integration role: Defines high-size close glyph visuals across UI states.
- Risks: Slight path offset errors become obvious at this size.
- Study notes: Maintains same state/color scheme as smaller sizes, aiding visual consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_39px.bmp`
- Purpose: Raster sprite strip for 39px close-button states.
- Important symbols/config: BMP data likely includes alpha and repeated vertical state frames.
- Dependencies: Paired with 39px SVG.
- Integration role: Theme asset for another size bucket (likely DPI/window-frame scaling).
- Risks: Manual binary edits are impractical; regression detection requires visual checks.
- Study notes: Keep naming/state ordering consistent with sibling close glyph assets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_39px.svg`
- Purpose: Vector source for 39px close-button state strip.
- Important symbols/config: `id="bitmap:39-32"`, `width="39"`, `height="312"`; 8 path instances, same color triad.
- Dependencies: Source for 39px BMP.
- Integration role: Editable authoritative artwork for this scale.
- Risks: Matrix scale `1.5` and large negative coordinates increase chance of accidental misalignment.
- Study notes: Geometry scales proportionally from smaller variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_52px.bmp`
- Purpose: Raster sprite strip for 52px close-button states.
- Important symbols/config: Very large BMP binary, likely highest-size close glyph variant.
- Dependencies: Paired with 52px SVG.
- Integration role: Used for large frame/DPI rendering paths.
- Risks: Biggest file means highest churn cost and hardest reviewability.
- Study notes: Validate visually at 1x/HiDPI after regeneration.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_52px.svg`
- Purpose: Vector master for 52px close-button state strip.
- Important symbols/config: `id="bitmap:52-32"`, `width="52"`, `height="416"`; transform scale `2.0001` and 8 paths using gray and two reds.
- Dependencies: Companion BMP output.
- Integration role: Top-end size definition for close glyph behavior states.
- Risks: Tiny transform precision choices (`2.0001`) may affect exact pixel snapping.
- Study notes: This file is the best place to alter style globally for largest close button.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_bottom.bmp`
- Purpose: Raster bottom-frame segment for blue window frame.
- Important symbols/config: Small 24-bit BMP (`5x6` implied by companion SVG) with simple border/fill bands.
- Dependencies: Paired with `blue_window_frame_bottom.svg`.
- Integration role: Tile/stretch segment for window bottom edge.
- Risks: Off-by-one color band edits can cause visible seam lines.
- Study notes: Very small asset; pixel-perfect parity with SVG matters.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_bottom.svg`
- Purpose: Vector definition of bottom frame segment.
- Important symbols/config: `id="bitmap:5-24"`, `width="5"`, `height="6"`; four rects with white fill and border colors `#909090` (upper) and `#aeaeae` (lower).
- Dependencies: Companion BMP.
- Integration role: Encodes bevel/light-shadow split for bottom frame edge.
- Risks: Changing stroke widths alters effective pixel geometry.
- Study notes: Two-tone top/bottom split suggests active/inactive or light/shadow styling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_left.bmp`
- Purpose: Raster left border strip for blue window frame.
- Important symbols/config: Long thin BMP likely repeating vertical border coloration.
- Dependencies: Paired with left SVG.
- Integration role: Side frame edge asset for composition/tiling.
- Risks: Any single-column color drift can create persistent border artifacts.
- Study notes: Derived from a minimal 3-rect SVG structure.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_left.svg`
- Purpose: Vector master for left frame border.
- Important symbols/config: `id="bitmap:8-24"`, `width="8"`, `height="184"`; 1px-equivalent left line split: `#909090` upper half, `#aeaeae` lower half, white interior.
- Dependencies: Companion BMP.
- Integration role: Defines left border tone and inactive/active-like vertical segmentation.
- Risks: Changing split point (`24.342`) may mismatch right side or corner joins.
- Study notes: Symmetry with right-side file is intentional.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_right.bmp`
- Purpose: Raster right border strip.
- Important symbols/config: Bitmap counterpart of mirrored left border.
- Dependencies: Paired with right SVG.
- Integration role: Right edge asset for frame assembly.
- Risks: Desync with left border causes asymmetric frame appearance.
- Study notes: Keep visually mirrored with left variant.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_frame_right.svg`
- Purpose: Vector master for right frame border.
- Important symbols/config: Same geometry as left but mirrored via `transform="scale(-1,1)"`; colors `#909090`, `#aeaeae`, `#fff`.
- Dependencies: Companion BMP.
- Integration role: Right border line with mirrored layout.
- Risks: Transform-based mirroring can break if widths/origins are edited incorrectly.
- Study notes: Prefer updating left/right together for consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_background.bmp`
- Purpose: Raster sprite strip of help-button circular backgrounds across states.
- Important symbols/config: BMP with repeated circular gradients/borders and multiple stacked states.
- Dependencies: Paired with help background SVG.
- Integration role: Background layer beneath “?” glyph for help caption button.
- Risks: State mismatch with glyph strip can produce wrong color pairing.
- Study notes: Contains blue-highlight and neutral gray states, repeated in sequence.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_background.svg`
- Purpose: Vector master for help-button background states.
- Important symbols/config: `id="bitmap:5-24"`, `width="5"`, `height="136"`; 8 rounded-rect rows (`rx/ry=.52917`) with neutral and blue strokes (`#aeaeae`, `#3096fa`, `#2979ff`), plus white base rect.
- Dependencies: Companion BMP; paired conceptually with help glyph strips (13px/19px).
- Integration role: Encodes per-state background/border colors for help button.
- Risks: Vertical order defines state mapping; metadata is non-functional but adds noise to diffs.
- Study notes: State pattern mirrors close/help glyph color variants (normal/hover/pressed repeated).

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_13px.bmp`
- Purpose: Raster sprite strip for 13px help “?” glyph states.
- Important symbols/config: BMP binary with repeated glyph silhouettes and per-state color changes.
- Dependencies: Paired with 13px SVG and help background strip.
- Integration role: Foreground symbol layer for small help button size.
- Risks: Misalignment relative to background sprite rows can blur or offset the “?”.
- Study notes: Keep synchronized with state ordering used in background asset.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_13px.svg`
- Purpose: Vector master for 13px help “?” glyph strip.
- Important symbols/config: `id="bitmap:13-32"`, `width="13"`, `height="104"`; 8 repeated question-mark paths with fills `#aeaeae`, `#3096fa`, `#2979ff`.
- Dependencies: Companion BMP; color coordination with help background SVG.
- Integration role: Defines small-size help icon foreground by UI state.
- Risks: Complex path math (curves + dot) makes manual edits error-prone.
- Study notes: Same glyph reused with y-offsets for each state frame.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_19px.bmp`
- Purpose: Raster sprite strip for 19px help “?” glyph states.
- Important symbols/config: BMP with larger glyph frames and repeated state sequence.
- Dependencies: Paired with 19px SVG and same-state background strip.
- Integration role: Foreground icon for larger help button size.
- Risks: Binary-only edits hide subtle anti-aliasing regressions.
- Study notes: Likely generated from SVG; verify pairing to matching 19px controls only.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_19px.svg`
- Purpose: Vector master for 19px help “?” glyph strip.
- Important symbols/config: `id="bitmap:19-32"`, `width="19"`, `height="152"`; 8 vertically stacked path copies, same semantic color set as 13px.
- Dependencies: Companion BMP; integrated with help background state strip.
- Integration role: Larger help glyph source for themed window caption button.
- Risks: State ordering/offset errors will map incorrect color to hover/pressed states.
- Study notes: Geometry scales from 13px version while preserving identical state semantics.

