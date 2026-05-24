### Chunk Notes: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `0-262144`)

**Purpose**
- Binary TrueType/OpenType font asset (`Ume P Gothic`, style `Regular`) likely used as a Japanese/CJK UI/text fallback in the Proton font bundle (based on path and embedded names).

**Important symbols / configuration observed**
- SFNT table directory includes: `GSUB`, `OS/2`, `cmap`, `cvt `, `fpgm`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `mort`, `name`, `post`, `prep`, `vhea`, `vmtx`.
- Layout features/tags visible: `kana`, `vert` (vertical substitution behavior), and `JAN ` in script/lang records.
- Embedded naming/license strings:
  - Family: `Ume P Gothic`
  - Style: `Regular`
  - PostScript-like name: `Ume-P-Gothic`
  - Author: `HORAI Wataru`
  - License text says free use/copy/distribute (commercial/noncommercial), “AS IS” warranty disclaimer.
- Large index/offset and instruction-heavy sections are present (hinting bytecode + glyph/metrics arrays), consistent with a large CJK-capable font.

**Dependencies**
- Runtime dependency on platform font engines/shapers (e.g., FreeType/HarfBuzz or OS equivalents) to parse TTF tables and apply GSUB features.
- Build-time/tooling dependency (if modified) on font tooling (`fonttools/ttx`, `otfinfo`, `fc-scan`) due to binary table/checksum complexity.

**Integration role**
- Likely a shipped font resource consumed directly by Proton/game runtime for glyph fallback and shaping.
- `vert`/`kana` feature presence suggests it is not just static Latin fallback; shaping behavior matters for Japanese text rendering modes.

**Risks**
- Binary asset is hard to diff/review manually; accidental corruption is easy without proper font tooling.
- Font parsing is historically security-sensitive in render stacks; malformed edits can trigger crashes or parser issues.
- Vertical/kana substitutions can alter in-game text layout unexpectedly if fallback order changes.
- License text is permissive in-file, but should still be mapped to repo policy/SPDX metadata explicitly.
- This is only chunk `1/17`; full cmap coverage, table integrity, and checksums cannot be confirmed from this slice alone.

**Study notes**
- Next verification steps: dump full table list/checksums (`ttx -l`), inspect naming/license fields (`otfinfo -i`), and validate shaping coverage for Japanese UI strings with and without vertical layout.
- Record file hash/version externally; embedded text includes “Look update time of this file.” but no reliable semantic version marker was evident in this chunk.
