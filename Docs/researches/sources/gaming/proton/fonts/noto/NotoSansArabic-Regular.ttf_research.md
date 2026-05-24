# Research: sources/gaming/proton/fonts/noto/NotoSansArabic-Regular.ttf

Source group: `group-017923-ba46118839b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/LICENSE`

- **Purpose**: Declares licensing for bundled Noto font software under **SIL Open Font License 1.1 (OFL)**, with copyright attributed to The Noto Project Authors (2018).
- **Important symbols/configuration**:
  - Defines key legal terms: `Font Software`, `Reserved Font Name`, `Original Version`, `Modified Version`, `Author`.
  - Core conditions:
    - Fonts/components cannot be sold standalone.
    - Redistribution/bundling allowed if copyright + license are preserved.
    - Modified versions cannot use reserved font names without permission.
    - Font software and derivatives must stay under OFL.
- **Dependencies**: Legal dependency for any redistribution pipeline touching these font files.
- **Integration role**: Governs how this font asset can be packaged with Proton/game runtime distributions and modified internally.
- **Risks**:
  - Non-compliance risk if license text is omitted in redistribution.
  - Naming risk if modified font binaries retain restricted names.
  - Re-licensing risk: derivative font binaries cannot be moved to another license.
- **Study notes**:
  - Confirm whether any `Reserved Font Name` is explicitly declared in the font package metadata.
  - Ensure release artifacts include this license text where required.

---

## FILE: `sources/gaming/proton/fonts/noto/NotoSansArabic-Regular.ttf`

- **Purpose**: Binary OpenType font asset (`Noto Sans Arabic Regular`) for Arabic script rendering.
- **Important symbols/configuration (from embedded tables/metadata in dump)**:
  - OpenType layout/shaping tables present: `GSUB`, `GPOS`, `GDEF` (critical for Arabic contextual shaping/positioning).
  - Standard font tables present: `cmap`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `OS/2`, `post`, `loca`, `glyf`, hinting tables (`fpgm`, `prep`, `cvt`), `gasp`, `DSIG`.
  - Embedded naming/version strings indicate:
    - Family/style: `Noto Sans Arabic Regular`
    - Version: `2.009`
    - Build hints include `ttfautohint`.
  - Embedded license string reiterates OFL 1.1.
- **Dependencies**:
  - Requires OpenType-capable text stack (e.g., shaping engine + rasterizer) to use `GSUB/GPOS` correctly.
  - Practical runtime dependency is on fontconfig/freetype/harfbuzz-like components (exact stack not shown in this file).
- **Integration role**:
  - Provides Arabic glyph coverage/shaping in the Proton font bundle path.
  - Likely fallback or primary Arabic UI/text font in environments lacking suitable system fonts.
- **Risks**:
  - If shaping tables are ignored, Arabic joins/diacritics will render incorrectly.
  - Binary corruption risk in repo workflows that treat `.ttf` as text.
  - License compliance still applies on redistribution/modification despite being a binary.
- **Study notes**:
  - Verify actual code/config that selects this font (fallback order, locales, fontconfig rules).
  - Validate Arabic rendering path with representative strings (joining forms + marks).
  - Keep binary diff discipline (`git lfs`/attributes as needed) to avoid noisy or broken commits.

