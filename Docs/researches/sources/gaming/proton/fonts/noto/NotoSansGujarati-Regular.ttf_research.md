# Research: sources/gaming/proton/fonts/noto/NotoSansGujarati-Regular.ttf

Source group: `group-017929-d259c49a6e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansGujarati-Regular.ttf`

- **Purpose**: TrueType Gujarati UI/text font asset (`Noto Sans Gujarati Regular`) used as a script-capable fallback/display font in the Proton font bundle.
- **Important symbols/configuration**:
  - OpenType/TTF tables present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, etc.
  - Script/shaping tags visible: `gujr`, `gjr2`.
  - Gujarati shaping feature tags visible: `abvs`, `blwf`, `blws`, `cjct`, `dist`, `half`, `haln`, `nukt`, `pres`, `psts`, `rkrf`, `rphf`, `vatu`, `mark`, `abvm`.
  - Name/license metadata in `name` table indicates:
    - Family/style: **Noto Sans Gujarati Regular**
    - Version: **2.101**
    - License: **SIL Open Font License 1.1**
- **Dependencies**:
  - Runtime rendering/shaping stack (outside this file): FreeType/font rasterizer + OpenType shaping engine (e.g., HarfBuzz/Uniscribe-like path) + font selection/config.
  - No code-level imports; this is a binary resource dependency.
- **Integration role**:
  - Provides Gujarati glyph coverage and OpenType shaping behavior for Proton-hosted apps/games when Gujarati text appears.
  - Likely participates in font fallback chain under Proton’s bundled Noto fonts.
- **Risks**:
  - Binary asset: hard to diff/review in normal code review.
  - Replacing/updating can silently change glyph metrics/shaping behavior and break UI/text layout.
  - License compliance must be preserved during redistribution (OFL notices/attribution handling).
- **Study notes**:
  - For deeper verification, inspect with `ttx`/`otfinfo` and test shaping with `hb-shape` on Gujarati sample strings.
  - Validate fallback behavior in Proton runtime by checking actual font resolution order (fontconfig/wine/proton config paths).

