# Research: sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansKR-UTF32-H

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansKR-UTF32-H`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansKR-UTF32-H/chunk-38d410f4005e-00001-of-00002_research.md` |
| 2 | 262144-323573 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansKR-UTF32-H/chunk-38d410f4005e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-38d410f4005e-00001-of-00002`

## `UniSourceHanSansKR-UTF32-H` (chunk `00001/00002`)

### Purpose
This is an Adobe CMap resource that maps **UTF-32 Unicode code points** to **CID glyph IDs** for the Source Han Sans KR font set, horizontal writing mode.

### Important symbols / configuration
- `%!PS-Adobe-3.0 Resource-CMap`: PostScript CMap resource format.
- `/CIDInit /ProcSet findresource begin`: requires Adobe CID CMap runtime.
- `/CMapName /UniSourceHanSansKR-UTF32-H`
- `/CIDSystemInfo`:
  - `/Registry (Adobe)`
  - `/Ordering (Identity)`
  - `/Supplement 0`
- `/CMapVersion 2.004`
- `/CMapType 1`
- `/WMode 0`: horizontal layout.
- `codespacerange` is `<00000000> <0010FFFF>` (full Unicode scalar range).
- Large mapping blocks via:
  - `begincidchar` (single code point -> CID)
  - `begincidrange` (contiguous ranges -> sequential CIDs)

### Dependencies
- Adobe CID/CMap interpreter support (`ProcSet (CIDInit)`).
- A matching CID-keyed font (here, Source Han Sans KR glyph set) whose CID ordering aligns with these indices.

### Integration role
- Serves as the character-to-glyph lookup layer for Korean/CJK rendering.
- Ensures Unicode text (including compatibility, symbol, and extension code points) resolves to the correct font CIDs in the Proton font pipeline.

### Risks / caveats
- Extremely large table: manual edits are high-risk and error-prone.
- Many compatibility mappings (e.g., `F900` block and supplementary ideographs) mean duplicates/alias mappings are expected; changing one can cause regressions.
- This is only chunk 1/2: structural completeness (`endcidrange`, `endcmap`, dictionary/end blocks) must be validated against chunk 2.
- CID values include high/internal ranges (e.g., 58xxx–63xxx), so mismatched font revisions can break rendering.

### Study notes
- If auditing correctness, script-parse for:
  - duplicate source code points,
  - CID collisions by block,
  - monotonicity/range continuity where expected.
- Confirm chunk 2 contains proper CMap closure and no truncated mapping entry.
- Keep Adobe license header intact when redistributing/modifying.

### Chunk 2: `chunk-38d410f4005e-00002-of-00002`

## `sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansKR-UTF32-H` (chunk `...00002-of-00002`)

- **Purpose**
  - This chunk is the tail of a **CMap resource**: it maps UTF-32 code points (`<0000XXXX>`, `<0002XXXX>`) to internal **CID** values for `Source Han Sans KR`.
  - It is data for glyph lookup, not executable logic.

- **Important symbols / configuration**
  - Repeating `begincidrange ... endcidrange` blocks define contiguous Unicode-to-CID mappings.
  - Many ranges are large and systematic (for example Hangul syllable blocks like `U+AC00..U+D7A3`) and many are sparse (CJK extensions and compatibility ideographs).
  - Includes final CMap terminators:
    - `endcmap`
    - `CMapName currentdict /CMap defineresource pop`
    - `%%EOF`

- **Dependencies**
  - Depends on a renderer/font stack that understands Adobe CMap syntax and CID-keyed fonts.
  - Must match the paired CIDFont glyph ordering for `Source Han Sans KR`; CID numbers are only meaningful with that exact font mapping.

- **Integration role**
  - In Proton/game text rendering pipelines, this file enables correct Korean/CJK character resolution by bridging Unicode input to font-internal glyph IDs.
  - Supports broad coverage: Hangul, fullwidth forms, enclosed/alphanumeric symbols, and high-plane CJK ideographs (`U+20000+` ranges).

- **Risks**
  - Any edit can silently break text shaping/rendering (wrong glyphs, tofu/missing glyphs).
  - Off-by-one range errors are easy in `begincidrange` tables.
  - Encoding/parsing assumptions (UTF-32 hex form, CMap grammar) are strict; truncation/corruption near EOF would invalidate the resource.

- **Study notes**
  - Treat as generated upstream font metadata; avoid hand-editing.
  - If validating, check:
    - CMap syntax integrity (`begincidrange`/`endcidrange` balance, proper EOF trailer).
    - Spot mappings in key blocks (Hangul syllables, fullwidth Unicode, selected CJK Ext-B points).
    - Consistency with companion Source Han Sans KR font assets.
