### CHUNK `chunk-536b3ebe04c6-00001-of-00002`  
**Source:** `sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf` (bytes `0-262144`)

**Purpose**
- This chunk is the start of a TrueType/OpenType font (`sfnt`) for **Noto Sans Sinhala UI Regular**.
- It appears intended to provide Sinhala-capable UI text rendering (likely fallback/system-style font behavior in Proton/Wine stacks).

**Important symbols / configuration seen**
- Core table directory is present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, plus hinting/program tables (`cvt `, `fpgm`, `prep`, `gasp`).
- Script/lang tags include `DFLT` and `sinh` (Sinhala shaping path).
- GPOS/GSUB feature tags visible include Indic/Sinhala shaping and positioning-style tags such as `abvm`, `curs`, `dist`, `kern`, `mark`, and GSUB-side tags including `abvs`, `blws`, `pres`, `psts`, `rphf`, `vatu` (and related entries).
- A `GOOG` marker appears in metadata area, consistent with Google/Noto build conventions.

**Dependencies**
- Requires a font rasterizer + shaper that understands OpenType layout tables (notably `GSUB/GPOS`), e.g. HarfBuzz + FreeType class of stack.
- Depends on Sinhala text shaping pipeline using the `sinh` script data.

**Integration role**
- Serves as a packaged binary font asset in Proton’s font set.
- Likely contributes Sinhala glyph coverage and correct script shaping for UI/text in games and launcher overlays when primary fonts lack Sinhala support.

**Risks**
- Binary-only asset: changes are hard to review semantically in normal diffs.
- `GSUB/GPOS` regressions can silently break Sinhala rendering (reordering/mark positioning/ligatures).
- Hinting/program table changes (`fpgm/prep/cvt`) can alter small-size readability.
- Chunk is partial; final naming/licensing/version metadata may be outside this slice.

**Study notes**
- For deeper validation, inspect with `ttx`/`otfinfo`/`hb-shape` to enumerate full feature lookups and test Sinhala sequences.
- Compare table checksums/offsets against the second chunk before concluding file integrity or version lineage.
