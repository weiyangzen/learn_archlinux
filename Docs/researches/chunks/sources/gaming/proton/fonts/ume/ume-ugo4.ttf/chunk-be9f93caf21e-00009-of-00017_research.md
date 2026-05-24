### Chunk Research Notes — `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `2097152-2359296`)

**Purpose (chunk-level)**
- This chunk is part of a binary TrueType font asset used by Proton’s font stack (`ume-ugo4.ttf`).
- File is TrueType (`sfntVersion 0x00010000`), size `4,202,348` bytes, with `18` font tables.

**What this chunk contains**
- The byte range falls inside the `glyf` table (glyph outlines), not source code or text tables.
- `glyf` table offset: `38012`; chunk maps to `glyf` bytes `2059140..2321284`.
- Overlaps glyph IDs `9177..10004` (`828` non-empty glyph records).
- For this file’s cmap, those glyphs map to Unicode range roughly `U+78BE..U+7DC7` (CJK-heavy region), so this slice is mainly packed outline/program data for many ideographs.

**Important symbols/configuration observed for this source**
- `numGlyphs = 15563` (`maxp`).
- `indexToLocFormat = 1` (long `loca` offsets; required to locate this chunk’s glyph boundaries).
- `unitsPerEm = 4096` (`head`), large design grid typical for detailed CJK glyphs.
- `GSUB` present (length `2464`) and `mort` present (length `2472`), indicating shaping/substitution logic exists in the font, though not in this chunk.
- `OS/2.fsType = 0x0008` (embedding/license-relevant restriction bit), important for redistribution policy.

**Dependencies**
- Runtime consumers: font rasterizers/shapers (e.g., FreeType/HarfBuzz via Proton/Wine stack).
- Internal table dependency: this chunk’s decoding depends on `loca`, `head`, `maxp`, and hint tables (`fpgm`, `prep`, `cvt`).

**Integration role in repository**
- Acts as a static binary resource for glyph fallback/coverage in gaming contexts.
- This chunk specifically contributes dense CJK glyph coverage, likely for in-game UI/text rendering where system fonts may be unavailable/inconsistent.

**Risks**
- Binary corruption risk: any byte edit here can break individual glyphs or entire font loading.
- Licensing/compliance risk: `fsType` indicates embedding constraints; packaging/distribution must be reviewed.
- Performance/size risk: large `glyf` footprint (3.97 MB) affects artifact size and load behavior.

**Study notes**
- Treat as data-only; no semantic “code” review is possible from raw bytes alone.
- For deeper analysis, inspect with `ttx -t glyf -t loca -t cmap` and diff at glyph level (not raw hexdiff).
- If optimization is needed, evaluate subsetting by Unicode ranges actually required by Proton title set.
