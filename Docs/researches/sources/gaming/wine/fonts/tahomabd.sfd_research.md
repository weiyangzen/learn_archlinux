# Research: sources/gaming/wine/fonts/tahomabd.sfd

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/fonts/tahomabd.sfd`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahomabd.sfd/chunk-efd3abb6d637-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahomabd.sfd/chunk-efd3abb6d637-00002-of-00003_research.md` |
| 3 | 524288-621648 | `Docs/researches/chunks/sources/gaming/wine/fonts/tahomabd.sfd/chunk-efd3abb6d637-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-efd3abb6d637-00001-of-00003`

## CHUNK Notes — `sources/gaming/wine/fonts/tahomabd.sfd` (bytes 0–262144)

**Purpose**
- FontForge SplineFontDB source for `WineTahomaBold` (`FamilyName: Tahoma`, `Weight: Bold`), used as Wine’s Tahoma Bold-compatible font source.
- Contains global font metadata plus a large set of glyph outlines/metrics and OpenType behavior definitions.

**Important symbols/configuration**
- Identity/metrics: `FontName: WineTahomaBold`, `TTFWeight: 700`, `OS2Vendor: 'Wine'`, `Encoding: UnicodeBmp`, `Ascent: 1638`, `Descent: 410`.
- Build/install hint: `UComments: "#pragma makedep install"`.
- Layout/shaping lookups defined early:
- Latin: `liga`, `frac`, `kern`.
- Arabic: `init`, `medi`, `fina`, multiple `rlig`/`liga`, plus `mark`/`mkmk`.
- Mark coverage also includes `hebr` and `nko`.
- Tables/config present: `cvt`, `VDMX`, `GaspTable`, extensive OS/2/hhea values, blue zones/stem snap data, TeX data.
- Glyph inventory in this chunk includes:
- Core Latin punctuation/digits/letters.
- Extended Latin accents and precomposed forms via `Refer` composites.
- Math/symbols (`Euro`, `integral`, `infinity`, etc.).
- Cyrillic block entries (`afii...` names).
- Ligature/fraction definitions (e.g., `onehalf`, `threequarters`, `uniFB01`, `uniFB02`).

**Dependencies**
- Authoring/build dependency on FontForge SFD processing to emit final font binaries.
- Runtime dependency on text shaping/rendering engines that consume GSUB/GPOS and kerning data (inferred from lookup tables).

**Integration role**
- Acts as a source asset in Wine font packaging, providing Tahoma Bold metric/coverage behavior for Windows app compatibility.
- Composite glyph strategy (`Refer`) reduces duplicated outlines and keeps consistency across accented/precomposed glyphs.

**Risks**
- This is chunk `1/3`; file view is partial and ends mid-glyph (`afii10098`), so completeness/correctness cannot be confirmed from this chunk alone.
- Any edits to OS/2/hhea/kerning/lookup data can cause layout regressions across scripts and UI metric mismatches.
- License/copyright fields indicate derived work; redistribution compliance needs to be preserved.

**Study notes**
- Useful anchors for further review in later chunks:
- `BeginChars: 65677 977` for total glyph scope.
- `Lookup:` blocks for script behavior.
- `Refer:` usage patterns for composites.
- `Kerns2:` density for spacing tuning hotspots.

### Chunk 2: `chunk-efd3abb6d637-00002-of-00003`

## `sources/gaming/wine/fonts/tahomabd.sfd` (CHUNK `chunk-efd3abb6d637-00002-of-00003`)

### Purpose
This chunk is the middle of a FontForge `.sfd` source for a bold Tahoma-compatible font. It defines a large script-coverage block, especially:
- Cyrillic extended glyphs (`uni04xx`, `afii10xxx`)
- Arabic base letters, marks, contextual forms, and presentation forms (`uni06xx`, `uniFExx`, `uniFBxx`)
- Small helper glyph components (`arabic_dot`, `arabic_2dots`, `arabic_ring`, `arabic_gaf_bar`)
- Embedded bitmap strikes (`BitmapFont` + many `BDFChar` entries)

### Important Symbols / Configuration
- `StartChar`/`EndChar` blocks: per-glyph outlines and metadata.
- `Encoding`, `Width`, `Flags`, `HStem`, `VStem`: Unicode mapping, metrics, hinting.
- `AnchorPoint`: mark/base attachment anchors for Arabic combining behavior.
- `Refer`: heavy composite reuse (builds many glyphs from base + dot/mark components).
- `Ligature2` / `Substitution2`: contextual shaping mappings for Arabic (`init`, `medi`, `fina`, `liga`, `rlig`) and presentation forms (FE/FB ranges).
- Named helper glyphs with non-standard encodings (e.g., `65537+`) used as reusable components.
- Two bitmap font blocks begin in this chunk, with per-size `BDFChar`/`BDFRefChar` definitions.

### Dependencies
- Intra-file dependencies are strong:
  - Many glyphs reference others by glyph index (`Refer: <glyph-id> ...`), including IDs outside this chunk.
  - Substitutions point to lookup names/subtables that are likely declared in other file regions.
- Arabic shaping behavior depends on consistent lookup graph and complete anchor topology across all related glyphs.

### Integration Role
- Provides script completeness and shaping fidelity for Wine-distributed Tahoma Bold source.
- Composite strategy reduces duplication and keeps dot/mark variants consistent.
- Embedded bitmap strikes support low-size rendering fallback/readability.

### Risks
- High coupling via numeric glyph references: reordering/removal can silently break composites.
- Lookup/subtable name mismatches can break Arabic shaping without obvious outline errors.
- Anchor misalignment risks incorrect diacritic placement.
- FE/FB presentation-form coverage is broad; regressions are easy when editing shared components.
- Chunk ends mid-bitmap section, so verification requires adjacent chunks for completeness.

### Study Notes
- Verify where lookups/subtables are declared and ensure names used here resolve.
- Map key Arabic base glyphs to their `.init/.medi/.fina` and FE/FB outputs to validate shaping graph.
- Audit shared components (`arabic_dot*`, `arabic_ring`, etc.) before any edits; they fan out to many glyphs.
- Confirm bitmap strike consistency with outline metrics (advance widths, baseline/vertical offsets).

### Chunk 3: `chunk-efd3abb6d637-00003-of-00003`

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
