# Research: sources/gaming/proton/fonts/noto/NotoSansArmenian-Regular.ttf

Source group: `group-017924-0cfd35de3154`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansArmenian-Regular.ttf`

- **Purpose**: Regular-weight Noto Sans Armenian TrueType font asset, likely used as Armenian script fallback for game/UI text rendering.
- **Important symbols/configuration**:
  - OpenType tables present: `GDEF`, `GPOS`, `GSUB`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `OS/2`, `post`, hinting tables (`fpgm`, `prep`, `cvt `).
  - Script/language shaping tags include `armn`; features shown include `kern`, `mark`, `liga`.
  - Name/license metadata indicates **Noto Sans Armenian Regular**, version **2.005**, vendor `GOOG`, SIL OFL 1.1 licensing text.
- **Dependencies**: Requires standard font stack support (FreeType/fontconfig + OpenType shaper such as HarfBuzz) to apply GSUB/GPOS shaping.
- **Integration role**: Bundled font resource under Proton’s Noto set; improves text coverage when host/game lacks Armenian-capable fonts.
- **Risks**:
  - Replacing with a different version may change glyph metrics/kerning and cause UI/text layout drift.
  - Binary corruption would fail fallback rendering for Armenian text.
  - License attribution/OFL text should be retained in redistribution.
- **Study notes**:
  - Verify table integrity/checksums and script coverage with `ttx -l` or `otfinfo`.
  - If updated, regression-test Armenian strings in representative game UIs for shaping/spacing changes.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansBengali-Regular.ttf`

- **Purpose**: Regular-weight Noto Sans Bengali TrueType font for Bengali complex-script rendering fallback.
- **Important symbols/configuration**:
  - OpenType tables include `GDEF`, `GPOS`, `GSUB`, `cmap`, `glyf`, metrics/hinting/name tables.
  - Script tag `bng2` appears, with complex shaping features including `abvm`, `dist`, `kern`, and GSUB features such as `akhn`, `blwf`, `blws`, `cjct`, `half`, `init`, `nukt`, `pres`, `pstf`, `psts`, `rphf`, `vatu` (plus `aalt`).
  - Name/license metadata shows **Noto Sans Bengali Regular**, version **2.002**, vendor `GOOG`, SIL OFL 1.1.
- **Dependencies**: Correct Bengali shaping depends heavily on HarfBuzz/OpenType feature execution; simple glyph rasterization alone is insufficient.
- **Integration role**: Core fallback font for Bengali text in Proton/Wine game environments, especially where bundled game fonts lack Indic coverage.
- **Risks**:
  - Any font swap can break conjuncts/reordering behavior or alter line height/advance widths.
  - Inconsistent shaper behavior across environments can expose script-specific regressions.
  - License and metadata should remain intact across packaging.
- **Study notes**:
  - Prioritize shaping validation (`hb-shape`) for conjuncts, reph, nukta, matra placement, and below/above marks.
  - Compare old/new font metrics before upgrade to catch UI clipping/overflow regressions.

