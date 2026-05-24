# Research: sources/gaming/proton/fonts/noto/NotoSansGujaratiUI-Regular.ttf

Source group: `group-017930-6ca92c69c5e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/fonts/noto/NotoSansGujaratiUI-Regular.ttf`

- **Purpose**
  - OpenType TrueType font asset for Gujarati UI text rendering in Proton’s bundled Noto font set.
  - Provides fallback/primary glyphs for Gujarati script in game/UI text paths.

- **Important symbols/configuration**
  - **Font identity (name table):** `Noto Sans Gujarati UI Regular`, version `2.101`.
  - **License metadata:** SIL Open Font License 1.1 text present in `name` strings.
  - **Core OpenType tables present:** `cmap`, `glyf`, `GSUB`, `GPOS`, `GDEF`, `OS/2`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `prep`, `fpgm`, `cvt `.
  - **Gujarati shaping features observed:** `abvm`, `blwf`, `blws`, `cjct`, `half`, `haln`, `nukt`, `pres`, `psts`, `rkrf`, `rphf`, `vatu`, plus Gujarati script tags (`gujr`, `gjr2`).

- **Dependencies**
  - Requires an OpenType-capable rasterizer/layout stack (typically FreeType + HarfBuzz via Wine/Proton text stack) to apply GSUB/GPOS shaping correctly.
  - Depends on Unicode text input and font fallback selection upstream.

- **Integration role**
  - Acts as a binary runtime resource under Proton font assets (`fonts/noto`), not application logic.
  - Ensures Gujarati ligatures/reordering/mark positioning render correctly in localized game UIs.

- **Risks**
  - Binary asset corruption/replacement risk (no source-level diffability).
  - If shaping engine support is incomplete, Gujarati text may degrade (broken ligatures/mark placement).
  - Version drift across bundled fonts can cause inconsistent rendering across environments.
  - License notice must remain intact for redistribution compliance.

- **Study notes**
  - For deeper verification, inspect with `ttx`/`otfinfo` to map exact Unicode coverage and feature-to-script/language bindings.
  - If debugging in Proton, validate fallback order and shaping behavior with known Gujarati test strings (reph, nukta, matra combinations).

