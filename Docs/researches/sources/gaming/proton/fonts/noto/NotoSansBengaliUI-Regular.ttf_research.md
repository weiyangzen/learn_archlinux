# Research: sources/gaming/proton/fonts/noto/NotoSansBengaliUI-Regular.ttf

Source group: `group-017925-13e77128f410`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/fonts/noto/NotoSansBengaliUI-Regular.ttf`

**Purpose**
- Bengali UI text font asset (Noto Sans Bengali UI, Regular) bundled for Proton font fallback/rendering.
- Provides script coverage and shaping behavior needed for Bengali text in game UIs and overlays.

**Important symbols / configuration (from OpenType tables in dump)**
- Core OpenType layout tables present: `GDEF`, `GSUB`, `GPOS`, `cmap`, `OS/2`, `head`, `hhea`, `hmtx`, `name`.
- Bengali shaping script tag appears as `bng2` with features like `abvm`, `abvs`, `blwf`, `blws`, `cjct`, `half`, `init`, `nukt`, `pres`, `pstf`, `psts`, `rphf`, `vatu`, plus `kern`.
- Hinting/program tables present: `cvt `, `fpgm`, `prep`, `gasp` (important for raster quality at small UI sizes).
- `name` table strings identify: **Noto Sans Bengali UI Regular**, version **2.002**, with SIL OFL 1.1 license text embedded.

**Dependencies**
- Requires an OpenType-capable shaping engine (typically HarfBuzz/FreeType stack in Linux/Proton path) to correctly apply `GSUB/GPOS` features.
- Depends on fontconfig/fallback ordering to be selected when Bengali glyphs are requested.

**Integration role**
- Acts as a fallback/coverage font in Proton’s bundled font set to prevent tofu/missing glyphs for Bengali.
- Supports UI-appropriate sans style consistent with Noto family across scripts.

**Risks**
- If fallback order is wrong, Bengali may render with inconsistent style or broken shaping.
- Version drift vs upstream Noto may cause differing glyph forms/metrics across environments.
- Missing or disabled shaping features would break conjuncts/marks placement even when glyphs exist.
- Hinting differences across rasterizers can affect small-text readability in-game.

**Study notes**
- Validate with `fc-match`/fontconfig priority and a HarfBuzz shaping test string (Bengali conjunct + vowel marks).
- For deeper audit, inspect with `ttx -l` and `hb-shape` to confirm feature application and glyph output.


