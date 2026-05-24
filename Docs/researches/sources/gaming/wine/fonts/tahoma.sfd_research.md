# Research: sources/gaming/wine/fonts/tahoma.sfd

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/fonts/tahoma.sfd`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahoma.sfd/chunk-9f864cb3eaf0-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahoma.sfd/chunk-9f864cb3eaf0-00002-of-00003_research.md` |
| 3 | 524288-649240 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahoma.sfd/chunk-9f864cb3eaf0-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9f864cb3eaf0-00001-of-00003`

## sources/gaming/wine/fonts/tahoma.sfd (chunk 1/3)

- **Purpose:** FontForge `.sfd` source for `WineTahoma` (Tahoma-compatible font used by Wine). This chunk contains global font metadata plus a large first block of glyph outlines/metrics.
- **Core configuration:**  
  - Identity/metrics: `FontName: WineTahoma`, `FamilyName: Tahoma`, `Ascent: 1638`, `Descent: 410`, `TTFWeight: 400`, `OS2Vendor: 'Wine'`.  
  - Licensing/packaging signals: copyright notice (Bitstream Vera-derived), `#pragma makedep install`, LGPL text in `LangName`.
  - OpenType setup: GSUB/GPOS lookups for `liga`, `frac`, Arabic shaping (`init/medi/fina/rlig`), `kern`, `mark`, `mkmk`.
  - Hinting/runtime tables present inline (`cvt`, `VDMX`, `GaspTable`, PostScript private hint values).
- **Important symbols/patterns in glyph data:**  
  - `StartChar`/`EndChar` blocks define glyph geometry (`SplineSet`) and metrics (`Width`, `HStem`, `VStem`).  
  - `Kerns2` entries attach pair kerning to many glyphs.  
  - `Ligature2` entries implement fraction/fi/fl behavior.  
  - `Refer` entries build composites from base glyphs + accents (heavy reuse strategy).
- **Coverage seen in this chunk:**  
  - Basic Latin punctuation/digits/letters.  
  - Extended Latin (accents, ligatures, symbols, fractions, currency/math signs).  
  - Significant Cyrillic block (`afii*` glyph names) starts here.  
  - `BeginChars: 65676 986` indicates broad total charset (full file needed for complete view).
- **Dependencies:**  
  - Requires FontForge SFD toolchain for editing/generation.  
  - Depends on OpenType layout consumers for GSUB/GPOS behavior.  
  - Wine font packaging/build scripts consume generated font artifacts.
- **Integration role:**  
  - Acts as editable source-of-truth for the Wine-distributed Tahoma replacement used by Windows apps/games under Wine, where metric and shaping compatibility are critical.
- **Risks/maintenance concerns:**  
  - High regression risk from manual outline/metric edits (kerning, line metrics, UI text fit).  
  - Complex shaping tables (Arabic/marks) are easy to break if lookup/anchor consistency drifts.  
  - Licensing/provenance text implies compliance constraints when redistributing/modifying.
- **Chunk-specific note:**  
  - This is a partial file view; chunk ends mid-glyph definition, so validation requires chunk 2/3 and 3/3 before drawing conclusions on full coverage or table completeness.

### Chunk 2: `chunk-9f864cb3eaf0-00002-of-00003`

## `sources/gaming/wine/fonts/tahoma.sfd` (chunk `00002/00003`)

### Purpose
This chunk is the core glyph-definition body of a FontForge `.sfd` source for Tahoma, covering many script blocks and shaping forms. It encodes vector outlines, composited glyph construction, OpenType shaping links, and a later transition into embedded bitmap glyph data (`BitmapFont` / `BDFChar`).

### Important symbols / configuration seen
- `StartChar` / `EndChar`: per-glyph records (e.g., Cyrillic, Arabic, presentation forms, punctuation, math/symbols).
- `Encoding`, `Width`, `Flags`: Unicode (and some private/custom `-1`) mapping + metrics + behavior flags (`W`, `HW`).
- `HStem` / `VStem`: hinting/stem definitions.
- `LayerCount`, `Fore`, `SplineSet`: vector outline layers and contour geometry.
- `Refer`: component reuse/composite glyph assembly by glyph index.
- `AnchorPoint`: mark/base attachment points (critical for Arabic marks).
- `Ligature2`, `Substitution2`, `LCarets2`: shaping/ligature behavior tied to lookup names like `'init'`, `'medi'`, `'fina'`, `'liga'`, `'rlig'`.
- `EndChars` then `BitmapFont` + many `BDFChar`: embedded bitmap strikes for small sizes/fallback rendering.

### Dependencies and internal coupling
- Heavy intra-file dependency via `Refer` numeric indices (e.g., dot/ring components and Arabic base forms reused widely).
- Shaping data depends on named lookup tables (`lookup 8/10/12/14/15/16/18` references in text), implying related lookup declarations exist elsewhere in the full file.
- Arabic mark behavior depends on consistent anchor naming (`Anchor-1`, `Anchor-7`, `Anchor-9`, `Anchor-10`, etc.).

### Integration role
- Supplies a compatibility font source for Wine’s Tahoma implementation with broad script coverage.
- This chunk specifically carries:
  - Extended Cyrillic/Latin diacritic glyphs.
  - Large Arabic shaping system (base forms + init/medi/fina variants + ligatures + marks).
  - Transition to bitmap glyph table for small-size raster output.

### Risks / maintenance concerns
- `Refer` index fragility: reordering glyphs can silently break composites.
- Arabic shaping is high-coupling: anchor misplacement or wrong substitution target can break joining/mark placement.
- Mixed vector + bitmap sections increase risk of visual mismatch across sizes.
- Chunk begins/ends mid-context (starts in spline data, ends mid-`BDFChar` list), so full validation requires adjacent chunks.

### Study notes
- Useful pattern: many Arabic variants are constructed from a smaller set of base glyphs (`Refer`), dots (`arabic_dot`, `arabic_2dots`, etc.), and lookup substitutions.
- To reason safely about edits, track three layers together: outline (`SplineSet`), attachment (`AnchorPoint`), and shaping mapping (`Substitution2`/`Ligature2`).
- For script QA, prioritize Arabic presentation forms and mark ligatures first; they are the densest and most interdependent region in this chunk.

### Chunk 3: `chunk-9f864cb3eaf0-00003-of-00003`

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
