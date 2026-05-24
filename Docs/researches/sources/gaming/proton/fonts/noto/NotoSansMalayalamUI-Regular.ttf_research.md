# Research: sources/gaming/proton/fonts/noto/NotoSansMalayalamUI-Regular.ttf

Source group: `group-017932-aeb1d2f14a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansKhmer-Regular.ttf`
- **Purpose:** Khmer-script regular UI/body font (Noto Sans), likely used as fallback coverage for Khmer text.
- **Important symbols/configuration:** Contains full OpenType shaping stack (`GDEF`, `GSUB`, `GPOS`) plus TrueType hinting programs (`fpgm`, `prep`, `cvt `). `name` table shows **Noto Sans Khmer Regular**, version **2.002** (GOOG), SIL OFL licensing text, and `ttfautohint` metadata for `khmr`.
- **Dependencies:** Needs complex-script shaping support (e.g., HarfBuzz/Uniscribe path) and a TrueType rasterizer (FreeType/Wine stack).
- **Integration role:** Supplies Khmer glyph + mark positioning/substitution behavior for Proton font fallback so in-game/UI text does not render as tofu.
- **Risks:** Regressions in `GSUB/GPOS` handling can break subscript/mark placement; metric or hinting changes can shift UI layout; fallback order issues can silently pick poorer fonts.
- **Study notes:** Validate with stacked consonants, coeng/subscript sequences, dependent vowels, and punctuation/digits in real game UI strings.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansMalayalamUI-Regular.ttf`
- **Purpose:** Malayalam **UI** variant of Noto Sans, tuned for small-screen/readability contexts.
- **Important symbols/configuration:** Includes `GDEF/GSUB/GPOS`; script/lang tags in layout data include `mlm2`/`mlym` and `MAL`; feature tags visible include `akhn`, `blwf`, `blws`, `half`, `haln`, `pref`, `pstf`, `psts`, `rlig`. `name` table shows version **2.101** and OFL text.
- **Dependencies:** Requires modern Indic shaping behavior; engines that mishandle `mlm2` features can produce wrong cluster forms.
- **Integration role:** Malayalam fallback font in Proton for UI/game text where Windows-targeted titles expect full script shaping.
- **Risks:** High shaping sensitivity (reordering/chillu/virama behavior); differences between legacy and modern shaping paths can cause inconsistent rendering.
- **Study notes:** Test chillus, reph-like sequences, ZWJ/ZWNJ interactions, and dense vowel-sign combinations at UI sizes.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansMeeteiMayek-Regular.ttf`
- **Purpose:** Meetei Mayek script support font (regular weight) from Noto Sans family.
- **Important symbols/configuration:** Has `GDEF/GSUB/GPOS` and standard TrueType tables; `name` table identifies **Noto Sans Meetei Mayek Regular**, version **2.001**, OFL licensing, and `ttfautohint` metadata.
- **Dependencies:** Needs shaping engine + rasterizer pipeline; OpenType layout is required for script-correct rendering beyond raw glyph mapping.
- **Integration role:** Provides fallback coverage for Meetei Mayek text in Proton/Wine environments.
- **Risks:** If shaping path is bypassed or partially supported, clusters/marks may render in visibly broken order; font fallback conflicts can hide issues until specific strings appear.
- **Study notes:** Verify mixed signs, final forms, punctuation, and digits in the target UI language flow.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansOlChiki-Regular.ttf`
- **Purpose:** Ol Chiki script coverage font (regular weight) for fallback rendering.
- **Important symbols/configuration:** Notably lacks `GDEF/GSUB/GPOS` in this dump (mostly simple TrueType tables: `cmap`, `glyf`, metrics, hinting). Glyph naming shows Ol Chiki block coverage (`uni1C50`–`uni1C7F`) plus currency/non-breaking-space entries; version **2.002**, OFL text, `ttfautohint` metadata for `olck`.
- **Dependencies:** Primarily relies on basic Unicode-to-glyph mapping and standard rasterization; less dependent on advanced shaping than Indic/Khmer files.
- **Integration role:** Fallback font for Ol Chiki text in Proton, preventing missing-glyph output.
- **Risks:** Since shaping tables are absent, any script behavior needing contextual substitution/positioning must come from text/input normalization rather than font layout logic.
- **Study notes:** Validate full alphabet, digits, punctuation, and line-wrap behavior in game chat/UI contexts.

