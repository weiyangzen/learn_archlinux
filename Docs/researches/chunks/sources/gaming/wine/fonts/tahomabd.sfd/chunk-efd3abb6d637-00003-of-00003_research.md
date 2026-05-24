## `sources/gaming/wine/fonts/tahomabd.sfd` (chunk `efd3abb6d637-00003-of-00003`)

**Purpose**
- This chunk is the tail of a FontForge `.sfd` source for Wine’s Tahoma Bold font, focused on embedded bitmap strikes (`BitmapFont`) and per-glyph bitmap data (`BDFChar`).
- It defines small-size rasterized glyphs for multiple pixel sizes (visible here: 11, 12, 13, 15, 16; plus the end of a prior strike).

**Important symbols / configuration**
- `BitmapFont: <size> <glyph_count> ...` blocks define each strike.
- `BDFStartProperties` includes key metrics/config:
  - `PIXEL_SIZE`, `POINT_SIZE`, `FONTBOUNDINGBOX`
  - `FONT_ASCENT`, `FONT_DESCENT`, `X_HEIGHT`, `CAP_HEIGHT`
  - `AVERAGE_WIDTH`, `FIGURE_WIDTH`, `AVG_LOWERCASE_WIDTH`, `AVG_UPPERCASE_WIDTH`
  - `CHARSET_REGISTRY "ISO10646"` / Unicode-oriented mapping
- `BDFChar: <gid> <unicode> <advance> <bbox/offset...>` entries provide glyph bitmap payloads.
- `BDFRefChar` entries indicate bitmap reuse/composition from another glyph (e.g., references to codepoints like `52`, `53`, `84`, `85`).

**Dependencies**
- Depends on FontForge SFD/BDF conventions and tooling for parsing/editing.
- Functionally tied to Wine font rendering assets (inference from path and `FONT_NAME "WineTahomaBold"` in properties).

**Integration role**
- Supplies hand-tuned bitmap strikes for UI-relevant small sizes, complementing outline glyph data so text renders closer to Windows Tahoma behavior in Wine.
- Includes broad codepoint coverage in this chunk: Latin, punctuation/math symbols, ligatures, fractions, and substantial Cyrillic/extensions.

**Risks**
- High fragility: manual edits to `BDFChar` metrics or bitmap strings can cause clipping, misalignment, or spacing regressions.
- Cross-size consistency risk: ascent/descent/cap/x-height shifts between strikes may create visual jumps across font sizes.
- Coverage/mapping risk: atypical entries (e.g., `65536`, repeated/variant codepoints, reference chars) can break if reordered or deduplicated incorrectly.

**Study notes**
- Treat each `BitmapFont` block as an independent strike; validate metrics and glyph coverage per size.
- When reviewing changes, diff by codepoint and advance/bbox values, not only bitmap payload strings.
- Pay special attention to shared/referenced glyphs (`BDFRefChar`) and Cyrillic/extended Unicode ranges, as regressions there are easy to miss.
