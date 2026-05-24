# Research: sources/gaming/proton/fonts/noto/NotoSansChakma-Regular.ttf

Source group: `group-017926-dd05d0a7e837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/fonts/noto/NotoSansChakma-Regular.ttf`

- **Purpose**: Static TrueType font asset for Chakma script coverage in Proton’s bundled Noto set; used as fallback when apps/games request Chakma text.
- **Important symbols/config**:
  - Core OpenType tables present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`.
  - Script shaping data appears Chakma-specific (`cakm` references, many Chakma glyph names like `kaa_chakma`, `iMatra_chakma`, below-form/yyaa/raa variants).
  - Metadata indicates `Version 2.002`, `NotoSansChakma-Regular`, Google/Monotype authorship, OFL 1.1 licensing text.
- **Dependencies**:
  - Runtime dependency on text stack components (font discovery + raster + shaping), typically Fontconfig/FreeType/HarfBuzz in Linux/Proton/Wine environments.
- **Integration role**:
  - Acts as a fallback/family member in `fonts/noto`, improving non-Latin script rendering reliability in games/UI overlays/chat.
- **Risks**:
  - Binary asset is hard to diff/review manually; shaping regressions are easy to miss without script-specific tests.
  - Version drift vs upstream Noto can leave missing glyph fixes or shaping improvements.
  - Complex combining behavior (matras/marks/stacked forms) can fail if shaping engine or fallback order is wrong.
- **Study notes**:
  - Validate with `hb-shape` and representative Chakma strings (especially mark + below-form combinations).
  - Inspect/compare with `ttx` dumps for `GSUB/GPOS` rule changes across versions.
  - Run `ots-sanitize` and `fc-scan` in CI-like checks for integrity and registration.

---

### FILE: `sources/gaming/proton/fonts/noto/NotoSansCoptic-Regular.ttf`

- **Purpose**: Static TrueType font asset for Coptic script support in Proton’s Noto bundle; used for fallback rendering of Coptic text.
- **Important symbols/config**:
  - OpenType tables present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`.
  - Feature/script hints in dump include `DFLT`/`copt` and shaping features like `mark`, `mkmk`, `ccmp`.
  - Glyph set includes extensive Coptic names (`Alfa-coptic`, `Shei-coptic`, old/dialect/cryptogrammic variants, Nubian punctuation forms).
  - Metadata shows `Version 2.001`, `NotoSansCoptic-Regular`, Google/Monotype attribution, OFL 1.1 license text.
- **Dependencies**:
  - Same runtime text pipeline requirements: font selection, TrueType rasterization, and OpenType shaping support.
- **Integration role**:
  - Provides script fallback coverage in Proton so applications with Coptic content do not render tofu/missing glyphs.
- **Risks**:
  - If fallback precedence is wrong, another font may override and lose intended Coptic shaping/mark behavior.
  - Binary-only updates can silently alter spacing/mark attachment, affecting UI alignment or readability.
  - Older version relative to upstream Noto may miss corrections.
- **Study notes**:
  - Test with `hb-shape` for combining-mark attachment and overline/macron-related forms.
  - Use `ttx` for table-level diffing (`GSUB/GPOS/name/cmap`) when updating.
  - Add smoke checks that verify glyph availability for key Coptic codepoint ranges.

