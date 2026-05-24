# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_restore_button_background.bmp

Source group: `group-018465-8fd98daca1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_23px.bmp`
- **Purpose:** Raster sprite sheet for the window **maximize glyph** at 23px scale.
- **Important symbols/config:** BMP header indicates 32bpp + bitfields/alpha; filename and paired SVG imply 8 stacked states.
- **Dependencies / integration role:** Binary asset consumed by Wine `aero.msstyles` resource loading for titlebar button rendering.
- **Risks / study notes:** If state order or alpha premultiplication is wrong, hover/pressed visuals break; keep in sync with the `23px.svg` source.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_23px.svg`
- **Purpose:** Vector source for 23px maximize glyph sprite.
- **Important symbols/config:** `id="bitmap:23-32"`, `width=23`, `height=184` (8 rows); stroke colors: `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies / integration role:** Authoring source likely rasterized to the paired BMP used at runtime.
- **Risks / study notes:** State semantics are positional (Y-order), so reordering rows changes UI behavior even if art looks correct.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_26px.bmp`
- **Purpose:** 26px raster maximize glyph state strip.
- **Important symbols/config:** 32bpp BMP with alpha; frame stack inferred from paired `26px.svg`.
- **Dependencies / integration role:** Used when caption metrics map to this size bucket.
- **Risks / study notes:** Scaling artifacts if generated from wrong DPI baseline; verify exact pixel snapping.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_26px.svg`
- **Purpose:** Vector definition for 26px maximize glyph.
- **Important symbols/config:** `bitmap:26-32`, `26x208`, 8 outlined squares, same three-state color set.
- **Dependencies / integration role:** Template/source for BMP sprite generation.
- **Risks / study notes:** `stroke-width=.52917` is larger than 23px variant; mismatched stroke widths across sizes can make controls feel inconsistent.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_32px.bmp`
- **Purpose:** 32px raster maximize glyph sprite strip.
- **Important symbols/config:** 32bpp + alpha BMP; likely 8 vertical states.
- **Dependencies / integration role:** Runtime resource for larger caption/button heights.
- **Risks / study notes:** Large strips are easy to mis-index in theme tables; test all button states, not only normal.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_32px.svg`
- **Purpose:** Vector source for 32px maximize glyph.
- **Important symbols/config:** `bitmap:32-32`, `32x256`, 8 rect glyph rows with gray/blue/blue/gray pattern repeated.
- **Dependencies / integration role:** Canonical editable art for corresponding BMP.
- **Risks / study notes:** Verify mapping of the second 4-state block (likely inactive/alternate state group).

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_39px.bmp`
- **Purpose:** 39px raster maximize glyph strip.
- **Important symbols/config:** 32bpp BMP with substantial vertical sprite data.
- **Dependencies / integration role:** High-size variant for scaled themes.
- **Risks / study notes:** Very tall strips are sensitive to off-by-one row slicing in resource extraction.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_39px.svg`
- **Purpose:** Vector maximize glyph at 39px.
- **Important symbols/config:** `bitmap:39-32`, `39x312`, 8 rect rows, `stroke-width=.79376`.
- **Dependencies / integration role:** Rasterization source for 39px BMP.
- **Risks / study notes:** Thick stroke + small inner void can reduce readability on non-integer scaling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_52px.bmp`
- **Purpose:** 52px raster maximize glyph strip.
- **Important symbols/config:** 32bpp BMP, very large 8-state vertical resource.
- **Dependencies / integration role:** Used for largest caption/button scaling tier.
- **Risks / study notes:** Memory/size cost rises; ensure loader picks correct size to avoid unnecessary scaling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_52px.svg`
- **Purpose:** Vector source for 52px maximize glyph.
- **Important symbols/config:** `bitmap:52-32`, `52x416`, 8 rows; `stroke-width=1.0584`.
- **Dependencies / integration role:** Authoritative editable source paired with BMP.
- **Risks / study notes:** Check consistent visual weight progression across 23/26/32/39/52 sets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_caption.bmp`
- **Purpose:** Tiny raster strip for maximize-caption styling.
- **Important symbols/config:** 1x58, 24bpp BMP (no alpha channel).
- **Dependencies / integration role:** Likely used as repeated/stacked color band in caption area.
- **Risks / study notes:** Single-pixel width means any color error becomes obvious as a full-line artifact.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_caption.svg`
- **Purpose:** Vector spec for `1x58` caption strip.
- **Important symbols/config:** `bitmap:1-24`; four fills (`#909090`, `#aeaeae`, `#fff`) arranged as top marker + two long white segments.
- **Dependencies / integration role:** Source definition for the paired BMP.
- **Risks / study notes:** Vertical segment boundaries encode state bands; document which Y-range maps to which state.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_close_button_background.bmp`
- **Purpose:** Raster background states for MDI close button.
- **Important symbols/config:** 6x40, 24bpp BMP; appears to include gray, bright red, dark red, disabled rows.
- **Dependencies / integration role:** Background layer behind the close “X” glyph.
- **Risks / study notes:** Close button colors are high-salience; incorrect row order can invert danger-state feedback.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_close_button_background.svg`
- **Purpose:** Vector background strip for MDI close button.
- **Important symbols/config:** `bitmap:6-24`; four outlined rect states: `#aeaeae`, `#ff1744`, `#d50000`, disabled gray fill/stroke.
- **Dependencies / integration role:** Paired with close glyph asset to compose final button.
- **Risks / study notes:** Includes metadata block (cc/dc/rdf) that is non-functional but should remain stable for reproducible exports.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_close_button_glyph.bmp`
- **Purpose:** Raster “X” glyph states for MDI close button.
- **Important symbols/config:** 10x40, 32bpp BMP; likely 4 stacked glyph colors matching background states.
- **Dependencies / integration role:** Foreground icon layered on corresponding background row.
- **Risks / study notes:** Anti-aliasing/alpha edges around diagonals are common source of fuzzy appearance on scale changes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_close_button_glyph.svg`
- **Purpose:** Vector close glyph strip.
- **Important symbols/config:** `bitmap:10-32`; four path-based “X” shapes in `#aeaeae`, `#ff1744`, `#d50000`, `#aeaeae`.
- **Dependencies / integration role:** State-aligned with close button background rows.
- **Risks / study notes:** Maintain exact Y-spacing so glyph state aligns with background state without offset.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_min_button_background.bmp`
- **Purpose:** Raster background strip for MDI minimize button.
- **Important symbols/config:** 6x40, 24bpp; four state rows, gray/blue/blue/disabled palette.
- **Dependencies / integration role:** Background layer for MDI minimize glyph.
- **Risks / study notes:** Near-identical to restore/min backgrounds; easy to accidentally cross-link wrong resource.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_min_button_background.svg`
- **Purpose:** Vector source for MDI minimize background.
- **Important symbols/config:** `bitmap:6-24`; state strokes `#aeaeae`, `#3096fa`, `#2979ff`, disabled gray.
- **Dependencies / integration role:** Paired with `mdi_min_button_glyph` strip.
- **Risks / study notes:** Keep state order identical across MDI min/restore assets for consistent interaction behavior.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_min_button_glyph.bmp`
- **Purpose:** Raster minimize-line glyph states for MDI button.
- **Important symbols/config:** 10x40, 32bpp; line glyph repeated across 4 states.
- **Dependencies / integration role:** Foreground icon rendered atop MDI minimize background.
- **Risks / study notes:** Horizontal line thickness is visually sensitive; single-pixel mismatch is noticeable.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_min_button_glyph.svg`
- **Purpose:** Vector MDI minimize glyph strip.
- **Important symbols/config:** `bitmap:10-32`; transformed group (`matrix(.8182...)`) and four horizontal rects in gray/blue/blue/gray.
- **Dependencies / integration role:** Source for raster glyph state strip.
- **Risks / study notes:** Non-1.0 X-scale transform can introduce raster rounding differences; verify output at exact pixel grid.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_restore_button_background.bmp`
- **Purpose:** Raster background strip for MDI restore button.
- **Important symbols/config:** 6x40, 24bpp; same 4-state palette pattern as min background.
- **Dependencies / integration role:** Background layer for restore glyph.
- **Risks / study notes:** Because background matches min variant, logical binding (not appearance) determines correct behavior.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_restore_button_background.svg`
- **Purpose:** Vector source for MDI restore background states.
- **Important symbols/config:** `bitmap:6-24`; four state rectangles with gray/blue/blue/disabled.
- **Dependencies / integration role:** Companion to restore glyph strip.
- **Risks / study notes:** Keep consistent state spacing with glyph sheet to avoid composite misalignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_restore_button_glyph.bmp`
- **Purpose:** Raster restore glyph states (overlapping-window symbol).
- **Important symbols/config:** 10x40, 32bpp; multi-element glyph with corner/top bar details.
- **Dependencies / integration role:** Foreground icon for MDI restore state strip.
- **Risks / study notes:** More complex than min glyph; easiest place for off-by-one and aliasing regressions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_mdi_restore_button_glyph.svg`
- **Purpose:** Vector restore glyph strip for MDI button.
- **Important symbols/config:** `bitmap:10-32`; outlined small squares plus top-edge bars; state colors gray/blue/blue/gray.
- **Dependencies / integration role:** Vector master paired with restore BMP.
- **Risks / study notes:** Mixed transforms and multiple primitives make this a good candidate for render-diff tests after edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_background.bmp`
- **Purpose:** Main window minimize button background sprite.
- **Important symbols/config:** 5x136, 24bpp; rounded-rect rows across 8 states.
- **Dependencies / integration role:** Background resource for non-MDI minimize caption button.
- **Risks / study notes:** 8-state strip likely maps active/inactive + normal/hot/pressed/disabled; confirm exact mapping in theme tables.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_background.svg`
- **Purpose:** Vector minimize background state strip.
- **Important symbols/config:** `bitmap:5-24`; 8 rounded `rect` rows (`rx/ry=.52917`) with gray/blue/blue/gray repeated.
- **Dependencies / integration role:** Source for 5x136 BMP.
- **Risks / study notes:** Rounded corners at tiny sizes can rasterize asymmetrically; verify left/right edge parity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_13px.bmp`
- **Purpose:** Raster minimize glyph strip for 13px button size.
- **Important symbols/config:** 13x104, 32bpp; 8 stacked horizontal-line states.
- **Dependencies / integration role:** Foreground glyph for 13px minimize button background.
- **Risks / study notes:** Small-size glyphs are most prone to blur; enforce nearest intended pixel alignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_13px.svg`
- **Purpose:** Vector source of 13px minimize glyph strip.
- **Important symbols/config:** `bitmap:13-32`, 8 horizontal rect lines in state colors; scaled group transform present.
- **Dependencies / integration role:** Rasterization source for `13px.bmp`.
- **Risks / study notes:** Ensure row-to-row spacing stays exactly one frame height to preserve state indexing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_19px.bmp`
- **Purpose:** Raster minimize glyph strip for 19px button size.
- **Important symbols/config:** 19x152, 32bpp; 8 state rows.
- **Dependencies / integration role:** Foreground asset for larger minimize button size bucket.
- **Risks / study notes:** Keep geometry proportional with 13px/other sizes so visual identity stays consistent across DPI tiers.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_19px.svg`
- **Purpose:** Vector source for 19px minimize glyph strip.
- **Important symbols/config:** `bitmap:19-32`, 8 horizontal line rows with same gray/blue palette pattern.
- **Dependencies / integration role:** Source art paired to `19px.bmp`.
- **Risks / study notes:** Last four rows mirror first four color logic; verify they correspond to intended inactive/secondary state group, not duplicate mistake.

