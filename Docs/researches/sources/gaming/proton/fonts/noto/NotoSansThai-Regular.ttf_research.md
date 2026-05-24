# Research: sources/gaming/proton/fonts/noto/NotoSansThai-Regular.ttf

Source group: `group-017937-3d37f4b1cd4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansThai-Regular.ttf`

- **Purpose**
  - Thai UI/text rendering asset (Noto Sans Thai, Regular).  
  - From embedded metadata: `Version 2.000`, `GOOG`, autohinted (`ttfautohint`), SIL OFL 1.1 licensed.

- **Important symbols / configuration**
  - OpenType tables present: `cmap`, `GSUB`, `GPOS`, `GDEF`, `OS/2`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `post`, `glyf`, etc.
  - Layout features visible: `aalt`, `ccmp`, `liga`, `kern`, `mark`, `mkmk`; script/lang system includes `thai` (plus `DFLT`).
  - Glyph set includes Thai base/consonant/vowel/tone marks and many alternates such as `.narrow`, `.small`, `.short`, and composed mark forms (e.g., nikhahit+tone combinations), indicating explicit Thai mark positioning/shaping support.

- **Dependencies**
  - Runtime consumers are expected to be text stack components (e.g., FreeType + HarfBuzz + fontconfig; and in Proton/Wine pipelines where applicable).
  - No source code dependency in this file itself; behavior depends on host shaper/rasterizer honoring GSUB/GPOS/mark features.

- **Integration role**
  - Likely acts as Thai fallback/coverage font in Proton gaming font bundle (inference from path `sources/gaming/proton/fonts/noto/...`).
  - Ensures Thai script readability and diacritic placement for game/UI strings.

- **Risks**
  - Binary asset: hard to diff semantically in code review.
  - Replacing/updating can cause subtle shaping regressions (tone mark placement, ligature behavior) across engines.
  - License obligations (OFL + trademark notices) must be preserved in redistribution/docs.
  - Potential rendering variance across platforms due to hinting/rasterizer differences.

- **Study notes**
  - If validating changes, test Thai samples with stacked marks and mixed punctuation in the actual Proton target runtime, not only desktop viewers.
  - Keep hash/version tracking for reproducibility since the file is prebuilt binary data.

