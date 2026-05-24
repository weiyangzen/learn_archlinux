# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_26px.bmp

Source group: `group-018464-764a7b9072fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_23px.bmp`
- **Purpose:** Raster sprite sheet for the blue window **Help (`?`) button glyph** at 23px size.
- **Important config/symbols:** BMP with `BITMAPV5`-style 124-byte DIB header, 32-bit pixel format, dimensions consistent with `23 x 184` (8 stacked states).
- **Dependencies/integration:** Paired with `blue_window_help_button_glyph_23px.svg`; consumed as theme bitmap in `aero.msstyles`.
- **Risks/study notes:** Binary diffs are noisy; verify per-state row ordering and alpha edges against SVG before changing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_23px.svg`
- **Purpose:** Vector source for the same 23px Help glyph atlas.
- **Important config/symbols:** `id="bitmap:23-32"`, `width="23"`, `height="184"`, 8 repeated `<path>` glyphs at different Y offsets; color set uses `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies/integration:** Likely conversion source for the BMP sprite sheet; shared state palette with other button assets.
- **Risks/study notes:** State order is positional (vertical); accidental path reorder changes runtime state mapping.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_26px.bmp`
- **Purpose:** 26px raster Help glyph sprite sheet.
- **Important config/symbols:** 32-bit BMP atlas, dimensions align with `26 x 208` (8 states).
- **Dependencies/integration:** Bitmap counterpart to `blue_window_help_button_glyph_26px.svg`.
- **Risks/study notes:** Keep per-size geometry and antialiasing consistent with neighboring 23/32/39/52 variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_26px.svg`
- **Purpose:** Vector definition for 26px Help glyph states.
- **Important config/symbols:** `id="bitmap:26-32"`, `width="26"`, `height="208"`, transform on root `<g>`, same 8-state stacked layout and three main stroke/fill tones.
- **Dependencies/integration:** Source-aligned with 26px BMP; participates in size-specific theme scaling set.
- **Risks/study notes:** Transform/coordinate edits can shift all states; check baseline alignment versus other sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_32px.bmp`
- **Purpose:** 32px raster Help glyph sprite sheet.
- **Important config/symbols:** 32-bit BMP, dimensions align with `32 x 256` (8 vertical frames).
- **Dependencies/integration:** Paired with `blue_window_help_button_glyph_32px.svg`.
- **Risks/study notes:** Any manual pixel edits risk inconsistent curve thickness vs vector source.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_32px.svg`
- **Purpose:** Vector atlas for 32px Help glyph.
- **Important config/symbols:** `id="bitmap:32-32"`, `width="32"`, `height="256"`, 8 `<path>` instances, palette matches smaller sizes.
- **Dependencies/integration:** Part of the same multi-size Help icon family used by theme button rendering.
- **Risks/study notes:** Keep proportional scaling coherent across all sizes to avoid visual jumps between DPI buckets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_39px.bmp`
- **Purpose:** 39px raster Help glyph sprite sheet.
- **Important config/symbols:** 32-bit BMP, dimensions align with `39 x 312` (8 frames).
- **Dependencies/integration:** Bitmap target for `blue_window_help_button_glyph_39px.svg`.
- **Risks/study notes:** Large binary blob; easy to desync from SVG during partial updates.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_39px.svg`
- **Purpose:** Vector source for 39px Help glyph states.
- **Important config/symbols:** `id="bitmap:39-32"`, `width="39"`, `height="312"`, 8 repeated path instances with larger radii/stroke proportions.
- **Dependencies/integration:** Same state palette semantics as other Help glyph sizes.
- **Risks/study notes:** Verify all 8 state rows remain equally spaced after edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_52px.bmp`
- **Purpose:** 52px raster Help glyph sprite sheet (largest in this group).
- **Important config/symbols:** 32-bit BMP, dimensions align with `52 x 416` (8-frame atlas).
- **Dependencies/integration:** Paired with `blue_window_help_button_glyph_52px.svg`.
- **Risks/study notes:** Biggest artifact surface; minor antialiasing changes become very visible at this size.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_help_button_glyph_52px.svg`
- **Purpose:** Vector atlas for 52px Help glyph.
- **Important config/symbols:** `id="bitmap:52-32"`, `width="52"`, `height="416"`, 8 stacked glyph paths with same neutral/light-blue/dark-blue palette.
- **Dependencies/integration:** Completes the Help glyph size ladder (23/26/32/39/52).
- **Risks/study notes:** Maintain exact state ordering; runtime lookup is likely index-based by row.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_background.bmp`
- **Purpose:** Raster background sprite for the **Maximize button** (rounded capsule outlines), stacked states.
- **Important config/symbols:** BMP appears 24-bit (no alpha channel), dimensions correspond to `5 x 136` (8 rows).
- **Dependencies/integration:** Counterpart to `blue_window_max_button_background.svg`; provides per-state button backdrop colors.
- **Risks/study notes:** 24-bit format means transparency behavior differs from glyph BMPs; compositing assumptions matter.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_background.svg`
- **Purpose:** Vector source for Maximize-button background state strip.
- **Important config/symbols:** `id="bitmap:5-24"`, `width="5"`, `height="136"`, 8 rounded `<rect>` entries; includes metadata block plus white base `<rect>`.
- **Dependencies/integration:** Supplies stroke color variants (`#aeaeae`, `#3096fa`, `#2979ff`) for different states.
- **Risks/study notes:** Background white fills on selected rows can change perceived icon contrast; verify against glyph overlays.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_13px.bmp`
- **Purpose:** Raster **Maximize glyph** sprite sheet at 13px (square outline icon), 8 states.
- **Important config/symbols:** 32-bit BMP, dimensions align with `13 x 104`.
- **Dependencies/integration:** Matches `blue_window_max_button_glyph_13px.svg`; layered with max-button background asset.
- **Risks/study notes:** Very small size is sensitive to 1px shifts; keep stroke alignment crisp.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_13px.svg`
- **Purpose:** Vector source for 13px Maximize glyph state strip.
- **Important config/symbols:** `id="bitmap:13-32"`, `width="13"`, `height="104"`, 8 `<rect>` outlines (no fill), state colors mirror other assets.
- **Dependencies/integration:** Works with matching background strip to render full button state.
- **Risks/study notes:** Do not alter rect size/position inconsistently across rows or state transitions will “jump.”

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_19px.bmp`
- **Purpose:** Raster Maximize glyph sheet at 19px, 8 states.
- **Important config/symbols:** 32-bit BMP, dimensions align with `19 x 152`.
- **Dependencies/integration:** Bitmap equivalent of `blue_window_max_button_glyph_19px.svg`; medium-size variant in same family.
- **Risks/study notes:** Keep palette and line-weight progression aligned with 13px and larger button assets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_max_button_glyph_19px.svg`
- **Purpose:** Vector source for 19px Maximize glyph strip.
- **Important config/symbols:** `id="bitmap:19-32"`, `width="19"`, `height="152"`, 8 square-outline rects at evenly spaced Y positions, using neutral + two blue tones.
- **Dependencies/integration:** Supports stateful maximize icon rendering in Aero theme.
- **Risks/study notes:** State sequencing is implicit by vertical order; document/verify mapping before reordering or pruning.

