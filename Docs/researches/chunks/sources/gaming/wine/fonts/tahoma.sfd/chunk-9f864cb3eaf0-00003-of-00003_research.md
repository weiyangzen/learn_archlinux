## Chunk: `sources/gaming/wine/fonts/tahoma.sfd` (bytes 524288–649240)

### Purpose
This tail chunk is the end of a FontForge SFD source for Wine’s Tahoma font, focused on embedded bitmap strikes and per-glyph bitmap data for multiple pixel sizes. It finishes the file (`EndSplineFont`), so it contains final authoritative bitmap/font property blocks.

### Important symbols and configuration
- Repeating `BitmapFont:` blocks define bitmap strikes (seen here for sizes including 9, 10, 11, 12, 13, 15, 16 px).
- `BDFStartProperties` / `BDFEndProperties` carry per-strike metrics and metadata:
  - `FONT`, `FONTBOUNDINGBOX`, `PIXEL_SIZE`, `POINT_SIZE`, `RESOLUTION_X/Y`
  - `FONT_ASCENT`, `FONT_DESCENT`, `X_HEIGHT`, `CAP_HEIGHT`
  - width stats (`AVERAGE_WIDTH`, `FIGURE_WIDTH`, `AVG_LOWERCASE_WIDTH`, `AVG_UPPERCASE_WIDTH`)
  - identity fields (`FONT_NAME "WineTahoma"`, `FACE_NAME "Tahoma"`, `FONT_VERSION`)
- `BDFChar:` records map glyph index + Unicode codepoint + metrics + encoded bitmap payload.
- Codepoint coverage in this chunk includes broad Latin, Latin Extended, Cyrillic (e.g., 1024+), punctuation, math/symbols (`8364`, `8482`, `8710`, `8800`, etc.), plus special/control-like entries (`127`, `160`, `65536`, `65537`).

### Dependencies
- Depends on FontForge SFD/BDF-style bitmap conventions for parsing/editing.
- Practical tool dependency: FontForge-compatible tooling to safely regenerate or modify bitmap strikes.
- Downstream consumers are font renderers used by Wine/font fallback paths (this file is data, not executable logic).

### Integration role
- Acts as static font asset data in the repository’s Wine font source set.
- Provides low-size bitmap strike detail for UI readability/compatibility where hinted bitmap rendering is used.
- This chunk is critical because it includes many final strike definitions and file terminators.

### Risks
- High corruption risk from manual edits: `BDFChar` lines are dense and positional; one malformed entry can break parsing or glyph mapping.
- Metadata consistency risk across strikes (same family/version/metrics expectations must remain coherent).
- Possible encoding/metadata oddities should be treated cautiously (e.g., `CHARSET_COLLECTIONS` value format varies between blocks).
- Coverage/regression risk if glyph indices or codepoint mappings are altered without render tests.

### Study notes
- Treat this file as generated binary-like source: edit through FontForge workflows, not hand patching.
- When auditing changes, diff at block level (`BitmapFont`/`BDFStartProperties`/`BDFChar`) and validate rendered output at each pixel size.
- Pay special attention to Unicode/codepoint continuity and strike metric consistency (`ASCENT`, `DESCENT`, `AVERAGE_WIDTH`) across sizes.
