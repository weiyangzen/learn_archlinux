### CHUNK `chunk-3af9aadb3676-00001-of-00003`  
**Source:** `sources/gaming/proton/fonts/noto/NotoSansSymbols2-Regular.ttf` (bytes `0-262144`)

- **Purpose**
  - Binary TrueType/OpenType font asset (`.ttf`) for symbol coverage in Proton’s font bundle.
  - Likely acts as fallback glyph provider for UI/game text containing symbols not covered by primary fonts.

- **Important symbols / configuration observed**
  - SFNT table directory is present with core and layout tables:
    - `cmap`, `glyf`, `loca`, `head`, `hhea`, `hmtx`, `maxp`, `OS/2`, `name`, `post`
    - OpenType shaping/layout tables: `GSUB`, `GPOS`, `GDEF`
    - `DSIG` also present.
  - Large mapping/metric blocks are visible in this chunk:
    - extensive `cmap`-like codepoint coverage records
    - large glyph metric/index data (`hmtx`/`loca`/`glyf` regions)

- **Dependencies**
  - Depends on runtime font/render stack (e.g., FreeType + HarfBuzz + fontconfig pathing in Linux/Proton/Wine environments).
  - No code-level dependency edges inside this file; it is a data artifact consumed by text renderers.

- **Integration role**
  - Packaged font resource under Proton’s Noto fonts path.
  - Used by font fallback/shaping pipeline during game/app rendering when symbol glyphs are requested.

- **Risks**
  - Binary corruption or accidental modification will cause missing-glyph/fallback regressions.
  - Any replacement/subsetting may break symbol coverage or shaping behavior (`GSUB/GPOS` effects).
  - Size/perf tradeoff: broad symbol coverage increases asset footprint.
  - License/compliance checks should be preserved when redistributing bundled fonts.

- **Study notes**
  - This is a **partial chunk** of one binary file; authoritative conclusions about full coverage/features need remaining chunks or full-file parsing.
  - Good follow-up inspection commands/tools:
    - `ttx -l NotoSansSymbols2-Regular.ttf` (table inventory)
    - `ttx -t cmap -t GSUB -t GPOS ...` (coverage/layout details)
    - `fc-scan` / `otfinfo` / `ftdump` for metadata and glyph counts.

