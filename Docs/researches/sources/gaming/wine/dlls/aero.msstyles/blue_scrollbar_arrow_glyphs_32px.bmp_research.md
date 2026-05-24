# Research: sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_32px.bmp

Source group: `group-018449-1cf7bd35ab41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_32px.bmp`
- **Purpose:** Packed bitmap sprite sheet for blue-theme scrollbar arrow glyphs at the 32px size tier.
- **Important symbols/configuration:**
  - BMP V5-style header (`BITMAPV5HEADER` size `0x7c`), pixel data offset `138`.
  - Dimensions: `32 x 640`, 32-bit (`32 x 640 x 32`), file size `82058` bytes.
  - Compression/masks: `BI_BITFIELDS` (`3`) with RGBA masks and alpha mask present.
  - Color space tag is `BGRs` (the BMP encoding for sRGB constant).
  - `640 / 32 = 20` stacked frames in one strip.
- **Dependencies:** Referenced by `aero.rc` (`ImageFile5` and `BLUE_SCROLLBAR_ARROW_GLYPHS_32PX_BMP BITMAP`).
- **Integration role:** Runtime theme resource consumed through `.msstyles` resource compilation; selected by size-based image selection in scrollbar glyph config.
- **Risks:** Any pixel-order/frame-order drift breaks state mapping; edits must preserve alpha + exact strip geometry.
- **Study notes:** Pairs with `blue_scrollbar_arrow_glyphs_32px.svg`; BMP is the directly embedded artifact.

---

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_32px.svg`
- **Purpose:** Vector source for the 32px scrollbar arrow glyph sprite strip.
- **Important symbols/configuration:**
  - Root id `bitmap:32-32`, `width="32"`, `height="640"`, `viewBox="0 0 8.4668 169.33"`.
  - 40 `<path>` elements, 12 `<g>` groups.
  - Uses repeated chevron geometry via transforms (`translate`, `matrix`, mirrored `matrix(-2...)`).
  - Color tokens used for state variants: `#3096fa`, `#fff`, `#aeaeae` (plus unfilled/default-black paths).
- **Dependencies:** Listed in `Makefile.in` generated-SVG list; corresponding BMP is what `aero.rc` embeds.
- **Integration role:** Authoring/maintenance source that defines per-state arrow visuals and orientation variants before/alongside BMP output.
- **Risks:** Transform-heavy layout is fragile; small coordinate edits can misalign multiple states. Keeping SVG/BMP visually in sync is a maintenance hotspot.
- **Study notes:** Frame-strip design matches the 20-frame BMP layout pattern for this size class.

---

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_39px.bmp`
- **Purpose:** Packed bitmap sprite sheet for blue-theme scrollbar arrow glyphs at the 39px size tier.
- **Important symbols/configuration:**
  - BMP V5-style header (`BITMAPV5HEADER`), pixel data offset `138`.
  - Dimensions: `39 x 780`, 32-bit, file size `121818` bytes.
  - `BI_BITFIELDS` with RGBA masks and alpha channel; `BGRs` color-space marker.
  - `780 / 39 = 20` stacked frames.
- **Dependencies:** Referenced by `aero.rc` (`ImageFile6` and `BLUE_SCROLLBAR_ARROW_GLYPHS_39PX_BMP BITMAP`).
- **Integration role:** Selected as the larger size-tier asset in the scrollbar arrow glyph image set (`ImageSelectType = Size`, `MinSize` thresholds).
- **Risks:** Same as 32px sheet: strict dependence on frame order, dimensions, and alpha. Any mismatch with style-state indexing causes wrong glyphs.
- **Study notes:** Binary structure mirrors 32px version; only geometry/size and payload length differ.

---

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_39px.svg`
- **Purpose:** Vector source for the 39px scrollbar arrow glyph strip.
- **Important symbols/configuration:**
  - Root id `bitmap:39-32`, `width="39"`, `height="780"`, `viewBox="0 0 10.319 206.37"`.
  - 40 `<path>` elements, 8 `<g>` groups.
  - Reuses mirrored/translated path pairs to encode arrow directions and state rows.
  - State colors again use `#3096fa`, `#fff`, `#aeaeae`.
- **Dependencies:** Included in `Makefile.in` SVG asset list; companion BMP is referenced in `aero.rc`.
- **Integration role:** Editable vector definition for the 39px tier in the multi-size scrollbar glyph family (`13/16/20/26/32/39/52px`).
- **Risks:** Mixed transforms (`translate`, `matrix(-1...)`) increase risk of asymmetric edits; naming/id (`bitmap:39-32`) is non-obvious and easy to misinterpret.
- **Study notes:** Structure is similar to 32px SVG but with larger path coordinates and slightly different grouping strategy.

