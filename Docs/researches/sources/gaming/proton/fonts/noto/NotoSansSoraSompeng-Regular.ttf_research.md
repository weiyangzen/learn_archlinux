# Research: sources/gaming/proton/fonts/noto/NotoSansSoraSompeng-Regular.ttf

Source group: `group-017933-460016c1759f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansOriyaUI-Regular.ttf`

- **Purpose**
  - Noto UI font for the Oriya/Odia script, bundled as a runtime font asset for game/application text rendering.
  - Metadata indicates `Noto Sans Oriya UI Regular`, version `2.000`, licensed under `SIL OFL 1.1`.

- **Important symbols/configuration**
  - OpenType layout present: `GDEF`, `GSUB`, `GPOS` (plus `cmap`, `glyf`, `name`, etc.).
  - Script tags include `ory2` and `DFLT`.
  - GSUB features include `abvs`, `akhn`, `blwf`, `blws`, `calt`, `cjct`, `haln`, `nukt`, `pres`, `pstf`, `psts`, `rphf`, and stylistic sets `ss01..ss03`.
  - GPOS features include `abvm`, `blwm`, `mark`.
  - `cmap` covers broad Oriya range (`U+0B01..U+0B77`), Oriya digits (`U+0B66..U+0B6F`), control joiners (`U+200C/U+200D`), dotted circle (`U+25CC`), and common punctuation/symbols.

- **Dependencies**
  - Requires an OpenType shaping stack (inference: HarfBuzz-class shaper + FreeType-class rasterizer) to apply Oriya shaping/mark placement correctly.
  - Depends on engine handling of Indic script model (`ory2`) and ZWJ/ZWNJ behavior.

- **Integration role**
  - Acts as script-specific coverage in Proton’s Noto font set, likely used as fallback when UI/game text includes Oriya.
  - Larger binary (`~95.8 KB`) reflects full glyph + shaping support.

- **Risks**
  - If shaping/layout is bypassed, output will degrade (broken conjuncts/matra placement).
  - If fallback order is wrong, another font may capture characters and render inconsistently.
  - Font updates can change glyph metrics/line breaks in UI.

- **Study notes**
  - Good file to study Indic OpenType practice: compare `ory2` feature ordering and lookup wiring in GSUB/GPOS.
  - Presence of named conjunct glyphs and feature tags gives a concrete map of Odia shaping behavior.

---

## FILE: `sources/gaming/proton/fonts/noto/NotoSansSoraSompeng-Regular.ttf`

- **Purpose**
  - Noto font for Sora Sompeng script, packaged as a compact fallback/rendering asset.
  - Metadata indicates `Noto Sans Sora Sompeng Regular`, version `2.100`, `SIL OFL 1.1`.

- **Important symbols/configuration**
  - Tables are minimal: no `GDEF/GSUB/GPOS`; includes `cmap`, `glyf`, `name`, metrics tables, `DSIG`.
  - `cmap` uses format 12 for supplementary-plane coverage and maps:
    - Letters `U+110D0..U+110E8`
    - Digits `U+110F0..U+110F9`
    - Basic spacing/hyphen chars (`U+0020`, `U+002D`, `U+00A0`, `U+2010`).
  - Small binary (`~8.2 KB`) aligns with a compact, script-focused set.

- **Dependencies**
  - Needs renderer support for Unicode supplementary-plane code points (non-BMP) and cmap format 12.
  - Does not rely on complex OpenType shaping tables in this build.

- **Integration role**
  - Provides dedicated Sora Sompeng coverage in Proton’s bundled Noto fallback set.
  - Likely selected only when text contains `U+110D0` block code points.

- **Risks**
  - Environments lacking non-BMP/font-cmap12 support will fail to render these glyphs.
  - Narrow punctuation/Latin coverage means mixed-script text will require additional fallback fonts.
  - If script handling expectations change (future shaping requirements), this table-minimal build may be insufficient.

- **Study notes**
  - Useful contrast against the Oriya file: this is a straightforward “codepoint-to-glyph” font with minimal layout complexity.
  - Good candidate for testing fallback-chain correctness for minority-script coverage.

