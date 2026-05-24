# Research: sources/gaming/proton/fonts/noto/NotoSansDevanagariUI-Regular.ttf

Source group: `group-017927-371a8e84a72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansDevanagariUI-Regular.ttf`

### Purpose
- Bundled TrueType UI font for Devanagari script rendering in the Proton gaming font set.
- Provides script shaping and positioning data needed for complex Indic text layout.

### Important symbols / configuration
- Font identity:
  - Family: **Noto Sans Devanagari UI**
  - Style: **Regular**
  - Version: **2.002** (`NotoSansDevanagariUI-Regular`)
- Size/structure:
  - 215 KB, TrueType with **17 tables**
  - **966 glyphs**
  - `unitsPerEm=1000`, `usWeightClass=400`
- Key OpenType tables present:
  - `GSUB`, `GPOS`, `GDEF` (complex shaping core)
  - `cmap`, `glyf`, `loca`, `hmtx`, `name`, `OS/2`, hinting tables (`fpgm`, `prep`, `cvt`)
- Script/language system in shaping tables:
  - Scripts: `DFLT`, `dev2`
- Notable GSUB features:
  - `abvs`, `blwf`, `blws`, `cjct`, `half`, `haln`, `nukt`, `pres`, `psts`, `rkrf`, `rphf`, `vatu`, `locl`, `aalt`
- Notable GPOS features:
  - `abvm`, `dist`, `kern`, `mark`

### Dependencies
- Runtime text stack must support OpenType shaping for Indic scripts (GSUB/GPOS-aware shaping engine).
- Depends on consumers honoring mark positioning and conjunct substitution logic.
- No code dependency by itself; data dependency for any Devanagari text path.

### Integration role
- Serves as a fallback/explicit script font in `sources/gaming/proton/fonts/noto/`.
- Likely used when games or Wine/Proton text paths require Devanagari glyph coverage and shaping quality.
- Complements broader Noto bundle for multilingual UI coverage.

### Risks
- If removed or not loaded, Devanagari text may render with missing glyphs/tofu or broken conjuncts.
- If shaping engine is incomplete, text may show incorrect matra/reph/ligature placement despite glyph presence.
- `dev2` script tag reliance may expose compatibility gaps in older layout engines.
- Binary asset updates can silently regress metrics/line layout; needs visual regression checks.

### Study notes
- License metadata indicates **SIL Open Font License 1.1** (`fsType=0`, installable embedding).
- Includes autohinting metadata (`ttfautohint`), so rasterization behavior is partly hint-table dependent.
- `cmap` only shows format-4 subtables (platform 0/3 and 3/1), so coverage and mapping behavior should be validated on target renderers.
- Large `glyf` + meaningful `GSUB/GPOS` footprint confirms this is a full shaping-capable UI font, not a minimal glyph subset.

