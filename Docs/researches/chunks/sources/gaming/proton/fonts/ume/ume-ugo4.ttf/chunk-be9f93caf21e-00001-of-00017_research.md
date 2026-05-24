### CHUNK: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `0-262144` of `17`)

**Purpose**
- Binary TrueType font asset used in Proton’s font bundle, likely for Japanese/CJK text rendering and fallback in game/UIs.

**Important symbols / configuration observed**
- SFNT/TrueType table directory is present with major tables: `head`, `hhea`, `maxp`, `OS/2`, `cmap`, `glyf`, `loca`, `hmtx`, `name`, `post`, plus hinting tables (`fpgm`, `prep`, `cvt `, `gasp`).
- Layout/shaping tables include `GSUB` and `mort`, indicating substitution behavior (including legacy Apple-style morphing support).
- Vertical metrics/layout tables exist (`vhea`, `vmtx`), suggesting support for vertical text flow.
- Feature/script strings visible in chunk include `kana`, `JAN`, and `vert`, consistent with Japanese and vertical-forms handling.
- Large glyph/cmap payload is visible; appears to include broad codepoint coverage.

**Dependencies**
- No source-code dependency in this chunk; runtime dependency is through font stack/renderers (e.g., FreeType/HarfBuzz/fontconfig via Wine/Proton paths).

**Integration role**
- Acts as a shipped font file consumed by Proton/Wine runtime for glyph fallback and shaping when games request unavailable system fonts.
- Vertical and GSUB features imply it is not just “bitmap fallback” but a shaping-capable text asset.

**Risks**
- This chunk is partial (`1/17`); full metadata (family naming, version, license text, full cmap coverage) cannot be confirmed here.
- Font corruption risk if any table offsets/checksums are wrong across full file.
- Licensing/compliance risk cannot be evaluated from this chunk alone.

**Study notes**
- Next validation pass should use full file with `ttx`/`otfinfo`/`ftdump` to extract:
  - full `name` table (family/subfamily/version),
  - exact Unicode coverage from `cmap`,
  - GSUB feature list and script/langsys mapping,
  - table checksums and offset integrity.
- Compare with neighboring Proton font assets to confirm fallback ordering and intended locale behavior.
