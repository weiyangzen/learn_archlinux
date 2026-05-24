# Research: sources/desktop/qtbase/tests/baseline/painting/fonts/QtUnderlineTest2-Regular.ttf

Source group: `group-016852-9785cd870d6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/baseline/painting/fonts/QtUnderlineTest-Regular.ttf`

- **Purpose**: Test asset font for Qt painting baseline tests, likely focused on underline rendering behavior (from filename and embedded family/full names).
- **Important symbols/config**
  - Standard TrueType tables are present: `OS/2`, `cmap`, `cvt `, `fpgm`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `prep`.
  - Embedded naming metadata includes: `QtUnderlineTest-Regular`, version `1.000`, timestamp string `March 21, 2025`, generated with `FontCreator 15`.
  - Glyph naming coverage shown in `post` includes Latin set plus items like `uni00B2`, `uni00B3`, `uni00B9`, combining marks (`uni0302`, `uni0304`, etc.), and ligatures (`uniFB01`, `uniFB02`).
- **Dependencies**: Consumed by Qt text/font stack in tests (Qt font loading/rasterization path; typically FreeType-backed on many platforms).
- **Integration role**: Repository-pinned binary baseline input; test expectations depend on this exact font’s outlines/metrics/hinting programs.
- **Risks**
  - Binary/non-text asset: hard to review in diffs; accidental regeneration may silently change glyph metrics/hinting.
  - Rendering can vary across rasterizers/platforms if tests are not fully isolated to this font + fixed engine settings.
  - Metadata indicates tool-generated font; reproducibility depends on exact FontCreator pipeline/settings.
- **Study notes**
  - For deeper inspection, use `fonttools/ttx` to extract numeric underline-related metrics (`post`, `OS/2`, `hhea`) and compare against test assertions.
  - Keep checksums/table order stable if tests include strict binary or rendered baseline matching.

## `sources/desktop/qtbase/tests/baseline/painting/fonts/QtUnderlineTest2-Regular.ttf`

- **Purpose**: Second variant of underline test font for Qt baseline painting tests (`QtUnderlineTest2`), likely used to validate alternate underline edge cases versus the first font.
- **Important symbols/config**
  - Same core TrueType table set appears (`OS/2`, `cmap`, `glyf`, `name`, `post`, hinting tables, etc.).
  - Naming metadata includes `QtUnderlineTest2 Regular` / `QtUnderlineTest2-Regular`, version `1.000`, and same `March 21, 2025` + `FontCreator 15` provenance.
  - Character/glyph naming list is broadly similar to the first file (Latin + combining marks + selected symbol/ligature entries).
- **Dependencies**: Same Qt font rendering pipeline in test runtime; used as deterministic font input under `qtbase/tests/baseline/painting/fonts`.
- **Integration role**: Companion baseline font enabling multi-font comparison in underline rendering tests (different outlines/metrics likely encoded in `glyf`/metrics tables).
- **Risks**
  - Same binary-review and reproducibility risks as file 1.
  - If `QtUnderlineTest` and `QtUnderlineTest2` drift unintentionally, tests may fail with hard-to-diagnose visual diffs.
- **Study notes**
  - Compare this file to `QtUnderlineTest-Regular.ttf` via `ttx -o` dumps (`hhea`, `hmtx`, `OS/2`, `post`, `glyf`) to identify the intended behavioral delta.
  - Document intended distinction (e.g., underline placement/thickness interaction) near tests to reduce future maintenance ambiguity.

