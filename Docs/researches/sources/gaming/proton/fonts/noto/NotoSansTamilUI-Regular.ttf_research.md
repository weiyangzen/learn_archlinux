# Research: sources/gaming/proton/fonts/noto/NotoSansTamilUI-Regular.ttf

Source group: `group-017935-583fd6db5b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansTamil-Regular.ttf`

- **Purpose:** Base Tamil script UI/text rendering font (Noto Sans Tamil Regular) packaged in Proton’s font set for game/UI fallback.
- **Important symbols/config:** OpenType TrueType tables present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, hinting tables (`cvt `, `fpgm`, `prep`), and `gasp`. Script/lang records include `DFLT` and Tamil (`tml2`), with shaping features like `abvm`, `abvs`, `dist`, `kern`, `akhn`, `haln`, `psts`, `subs`, `sups`.
- **Character/shaping coverage clues:** Glyph name set includes core Tamil letters, vowel signs, pre-half forms, alternate vowel-sign forms, Tamil digits/signs, and punctuation/symbols.
- **Metadata:** Family/name fields indicate **Noto Sans Tamil Regular**, version **2.002**, copyright Google/Monotype; generated with `ttfautohint`; SIL OFL 1.1 licensing text embedded.
- **Dependencies:** Requires OpenType shaping + Indic/Tamil handling in the text stack (e.g., HarfBuzz/Uniscribe + FreeType) for correct GSUB/GPOS behavior.
- **Integration role:** Acts as Tamil fallback/coverage font in Proton environments where games or launchers request Tamil glyphs.
- **Risks:** Wrong shaping engine/path can break conjunct/vowel mark placement; fallback order conflicts can mix metrics with other Tamil fonts; binary drift is hard to review without font-aware diff tooling.
- **Study notes:** Validate with `hb-shape`/`hb-view` Tamil samples, compare `cmap` + `hmtx` against system Tamil fallbacks, and check line-height behavior in actual game UI strings.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansTamilUI-Regular.ttf`

- **Purpose:** UI-optimized variant (**Noto Sans Tamil UI Regular**) for small-size/interface readability in Proton font fallback.
- **Important symbols/config:** Same core OpenType architecture as the non-UI file (`GDEF/GPOS/GSUB`, `cmap`, `glyf`, metrics/hinting tables), with Tamil shaping feature set and `DFLT`/`tml2` script handling.
- **Metadata differences:** Name records identify **Noto Sans Tamil UI Regular**, version **2.002**, same upstream ownership/licensing lineage (Google/Monotype, OFL 1.1, ttfautohint pipeline).
- **Dependencies:** Same shaping/rasterization requirements as above; correctness still depends on engine support for Tamil GSUB/GPOS logic.
- **Integration role:** Preferred for UI text where tighter readability/spacing behavior is desired; complements the non-UI family in fallback chains.
- **Risks:** Mixing UI and non-UI faces can cause subtle baseline/advance/line-gap inconsistencies; if fallback selection is nondeterministic, Tamil layout may visually jump between contexts.
- **Study notes:** Diff `hhea`/`OS/2`/`hmtx` metrics and sample-render both fonts at game HUD/menu sizes to confirm intended UI-vs-text behavior before changing fallback precedence.

