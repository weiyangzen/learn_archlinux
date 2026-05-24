# Research: sources/gaming/wine/fonts/ms_sans_serif.ttf

Source group: `group-019908-64645a18bfac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/fonts/ms_sans_serif.sfd`

- **Purpose**: FontForge source (`SplineFontDB`) for Wine’s **MS Sans Serif** replacement, with bitmap-focused glyph data and build directives for generating multiple Windows `.fon` variants.
- **Important symbols/config**
  - `UComments` contains many `#pragma makedep font ...` rules for codepages `1250–1257` and `874`, plus regular/bold(?) `.fon` families (`ssee*`, `ssef*`, `sserif*`).
  - `OnlyBitmaps: 1`, `AntiAlias: 0`, `DisplaySize: 13`, and embedded bitmap strikes (`BitmapFont: 13`, `16`, `20`).
  - OpenType lookups: `'liga'` (Latin/default), `'frac'` (fraction ligatures like `1/2`, `1/4`, `3/4`).
  - `OS2Vendor: 'Wine'`, `Encoding: UnicodeBmp`, large glyph set (`BeginChars: 65536 518`).
- **Dependencies**
  - FontForge format/tooling.
  - Wine build system consuming `#pragma makedep`.
  - Downstream font engines (GDI/Freetype) via generated binaries.
- **Integration role**: Source-of-truth editable font asset used to produce Wine-distributed TTF/FON-compatible UI font resources.
- **Risks**
  - Many placeholder/control/private glyphs with atypical widths (`2048`, very small widths, zero-width bidi markers); accidental edits can cause layout regressions.
  - Bitmap payload (`BDFChar` compressed strings) is fragile/manual-hostile.
  - Lookup-to-glyph mapping must stay coherent (fractions/diacritics).
- **Study notes**
  - Treat this as generated/curated binary-asset source, not normal hand-edited text.
  - Changes should be validated by regenerating outputs and checking codepage-specific `.fon` results.

## FILE: `sources/gaming/wine/fonts/ms_sans_serif.ttf`

- **Purpose**: Compiled TrueType binary corresponding to `ms_sans_serif.sfd`.
- **Important symbols/config**
  - Contains `EBDT/EBLC/EBSC` tables: embedded bitmap strikes are central.
  - Also has `GSUB`, `GPOS`, `cmap`, `OS/2`, `name`, `post`, etc.
  - Metadata matches source lineage: `MS Sans Serif`, version `001.000`, `OS2Vendor` = Wine, FontForge creation strings, LGPL text in name table.
- **Dependencies**
  - Consumed by Wine/runtime font stacks (Freetype/GDI-compatible consumers).
  - Should be regenerated from SFD, not directly edited.
- **Integration role**: Runtime-distributed font artifact that applications actually load.
- **Risks**
  - Binary table integrity (offsets/checksums/`loca`↔`glyf`) can break rendering if patched manually.
  - Drift risk if SFD and TTF are edited independently.
- **Study notes**
  - Use `ttx`/fonttools for inspection/diffing; keep edits in SFD then rebuild.

## FILE: `sources/gaming/wine/fonts/small_fonts.sfd`

- **Purpose**: FontForge source for Wine’s **Small Fonts** bitmap font family.
- **Important symbols/config**
  - `UComments` `#pragma makedep` rules generate codepage-specific `.fon` files (`smalle*`, `smae125*`).
  - `OnlyBitmaps: 1`, `DisplaySize: 11`, `AntiAlias: 1` (contrast with ms_sans_serif SFD), single bitmap strike (`BitmapFont: 11`).
  - Includes `'frac'` lookup for fraction substitutions; no broad `'liga'` set here.
  - Large multilingual coverage (`BeginChars ... 513`) including Latin/Cyrillic/Greek plus many placeholder `NameMe-*` and `afii*` glyph entries.
  - `OS2Vendor: 'Wine'`, plus unusual OS/2 typographic fields and `TeXData`/per-glyph `TeX` values.
- **Dependencies**
  - FontForge and Wine font build pipeline.
  - `.fon` generation path is directly encoded in `UComments`.
- **Integration role**: Editable source for compact UI bitmap font assets used where “Small Fonts” compatibility is needed.
- **Risks**
  - Placeholder glyphs and extreme metric values (`2048`, tiny widths) can create fallback/layout anomalies.
  - Non-obvious TeX/OS2 metric fields can be accidentally invalidated during edits.
- **Study notes**
  - Validate per-codepage outputs after edits; coverage consistency is as important as glyph shape.

## FILE: `sources/gaming/wine/fonts/small_fonts.ttf`

- **Purpose**: Compiled TrueType binary for `small_fonts.sfd`.
- **Important symbols/config**
  - Bitmap-font table stack present (`EBDT/EBLC/EBSC`), plus `GSUB/GPOS`, `cmap`, `name`, `OS/2`.
  - Name table identifies `Small Fonts`, version `001.000`, FontForge 2.0 provenance, Wine/LGPL metadata.
- **Dependencies**
  - Runtime font consumers in Wine and host font libraries.
  - Upstream SFD as canonical editable source.
- **Integration role**: Shippable runtime artifact for small-font rendering compatibility.
- **Risks**
  - Same binary-maintenance risks as other TTFs: do not patch raw bytes unless unavoidable.
  - Potential mismatch with SFD if regeneration workflow is bypassed.
- **Study notes**
  - Keep a source-first workflow (`.sfd` -> regenerated `.ttf`) and diff table-level changes after rebuild.

