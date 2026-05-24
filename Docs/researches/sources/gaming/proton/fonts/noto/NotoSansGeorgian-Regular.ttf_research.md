# Research: sources/gaming/proton/fonts/noto/NotoSansGeorgian-Regular.ttf

Source group: `group-017928-b1f3be959b73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansGeorgian-Regular.ttf`

### Purpose
Georgian-capable Noto Sans TrueType font asset (Regular weight) bundled for runtime text rendering in Proton/gaming contexts where Georgian UI/content must display correctly.

### Important symbols / configuration
- **Font identity metadata**
  - Family/Subfamily: `Noto Sans Georgian Regular`
  - Version: `2.001`
  - Foundry/ownership strings indicate Google + Monotype collaboration.
- **Core TrueType/OpenType tables present**
  - Layout/shaping: `GDEF`, `GPOS`, `GSUB`
  - Glyph data/metrics: `glyf`, `loca`, `hmtx`, `maxp`, `hhea`, `head`
  - Character mapping and naming: `cmap`, `name`, `post`
  - Hinting/programs: `fpgm`, `prep`, `cvt `, `gasp`
  - Compatibility metrics: `OS/2`
- **OpenType features/scripts visible**
  - Script tags: `DFLT`, `geor`
  - Features include `kern`, `mark`, `mkmk`, `aalt`, `case`, `ccmp`
- **Glyph naming coverage clues**
  - Many `uni10D*`, `uni10A*`, `uni2D*`, `uni1C9*` names indicate Georgian block support (Mkhedruli/Mtavruli/Nuskhuri-related codepoints and related marks).

### Dependencies
- Consumed by a font rasterizer/shaper stack (e.g., FreeType + HarfBuzz-like pipeline in host/client apps).
- Behavior depends on engine support for OpenType GSUB/GPOS features for correct mark placement/kerning.

### Integration role
- Static binary resource; no code execution logic.
- Provides fallback/primary Georgian typography for game/UI text under Proton font packaging.

### Risks
- **Binary opacity**: hard to diff-review in source control; regressions can hide in table-level changes.
- **Shaping sensitivity**: if consumer stack ignores GSUB/GPOS features, Georgian diacritics/kerning may degrade.
- **License compliance**: metadata states SIL OFL 1.1; redistribution should preserve license obligations and reserved naming rules.

### Study notes
- For deep validation, inspect with `ttx`/`otfinfo` to extract exact Unicode coverage, feature definitions, and table checksums.
- If debugging rendering issues, prioritize `cmap`, `GSUB/GPOS`, and hinting tables (`prep`/`fpgm`/`cvt `) plus runtime shaper logs.

