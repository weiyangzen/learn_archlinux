## CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1572864-1835008`)

### Purpose
This chunk is part of the TrueType `glyf` table payload (raw glyph outline/instruction data), not config/metadata text. It contributes rendered vector outlines and hint programs for a contiguous set of CJK glyphs.

### Important Symbols / Configuration
- File-level facts:
  - TrueType font, 18 tables, `numGlyphs=15563`, `unitsPerEm=4096`, `indexToLocFormat=1`.
  - Includes both `GSUB` and Apple `mort` shaping tables.
- Chunk mapping:
  - `glyf` table starts at file offset `238616`.
  - This chunk maps to `glyf` relative bytes `1334248..1596392`.
  - Overlaps glyph IDs `6625..7587` (963 glyphs).
- Glyph characteristics in this span:
  - All are **simple glyphs** (no composites in this slice).
  - Contours: min `1`, max `16`, avg `5.51`.
  - Per-glyph instruction bytes: min `3`, max `18`, avg `3.02`.
- Sample codepoint linkage from this range:
  - `gid 6625 -> uni675C (U+675C)`, up through examples around `U+6D9C`.
  - Indicates this region is dominated by CJK Unified Ideographs in this ordering band.

### Dependencies
- Structural dependency on:
  - `loca` (offset index into `glyf`)
  - `head.indexToLocFormat=1` (long offsets)
  - `maxp` limits (stack/instruction bounds)
- Runtime rendering dependency on rasterizers/layout engines (e.g., FreeType in Proton/Wine paths).
- Logical dependence with `cmap` for codepoint→glyph mapping; substitutions may pass through `GSUB`/`mort` before final glyph selection.

### Integration Role
- This chunk is core render data used after shaping/mapping, supplying:
  - contour endpoints/flags
  - coordinate deltas
  - short TrueType glyph programs
- In Proton context, this file likely serves fallback/coverage for Japanese/CJK UI/game text where Western fonts lack glyphs.

### Risks
- Any byte-level corruption here can produce:
  - missing tofu/invalid glyphs for a specific ideograph band
  - malformed outlines or rasterizer failures
- Because these are simple (non-composite) glyphs, corruption impact is localized but broad across ~963 directly encoded glyphs.
- The dense instruction+outline stream makes binary diffs hard to review semantically; table-aware validation is required.

### Study Notes
- For future chunk analysis, always first map file offset → table → glyph ID span via `glyf`+`loca`.
- If quality/debugging is needed:
  - dump glyphs in this ID range with `ttx -g` and inspect selected glyph XML
  - run OTS/fontTools validation after edits/repacking
  - test rendering with representative codepoints (`U+675C`, `U+699B`, `U+6C57`, `U+6D9C`) to confirm this band.
