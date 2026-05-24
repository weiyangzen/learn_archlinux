# Research: sources/security/gnupg/artwork/banner/banner-skyscraper.png

Source group: `group-026423-f5341c54c667`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/artwork/banner/banner-half.png`

- **Purpose**: Raster banner variant in portrait-ish format (`600x1200`, ratio `1:2`), likely for placements that need a tall half-width banner.
- **Important symbols/config**:
  - PNG, RGBA, 8-bit/channel, non-interlaced.
  - Key PNG chunks observed: `IHDR`, `sBIT`, `pHYs`, `tEXt(Software=www.inkscape.org)`, `IDAT`, `IEND`.
  - `pHYs`: `9452 x 9452` pixels/meter (~240 DPI).
  - MD5: `f210f5a642dca779318c30dee21296dd`.
- **Dependencies**:
  - Produced by Inkscape (embedded software text).
  - Likely coupled to `artwork/banner/banner.svg` and banner font assets (inference from folder contents/naming).
- **Integration role**:
  - In this repo scan, appears in research index/blueprint tracking, not in executable code paths.
  - Functions as a static design artifact for documentation/site/media pipelines.
- **Risks**:
  - Binary asset: poor diffability and review visibility.
  - No explicit color-profile chunks surfaced in quick scan (`iCCP/sRGB/gAMA` not seen), so cross-viewer rendering may vary.
- **Study notes**:
  - Treat as generated output; prefer editing source SVG and re-exporting.
  - Keep export settings documented to preserve reproducibility.

---

## FILE: `sources/security/gnupg/artwork/banner/banner-rectangle.png`

- **Purpose**: Landscape banner variant (`1200x600`, ratio `2:1`) for standard horizontal banner placements.
- **Important symbols/config**:
  - PNG, RGBA, 8-bit/channel, non-interlaced.
  - Key chunks observed: `IHDR`, `sBIT`, `pHYs`, `tEXt(Software=www.inkscape.org)`, `IDAT`, `IEND`.
  - `pHYs`: `9452 x 9452` pixels/meter (~240 DPI).
  - MD5: `52892f69acaebbbf8b41eb390f2e59fa`.
- **Dependencies**:
  - Inkscape export metadata present.
  - Likely part of same export family as `banner-full.png` / `banner.svg` (inference).
- **Integration role**:
  - Tracked as a research group artifact; no direct runtime references found in code grep.
- **Risks**:
  - Same binary-maintenance limitations as other PNGs.
  - Potential drift risk if multiple PNG variants are edited manually instead of regenerated.
- **Study notes**:
  - Useful as the “base” horizontal form factor to compare against other variants for consistency checks.

---

## FILE: `sources/security/gnupg/artwork/banner/banner-skyscraper.png`

- **Purpose**: Narrow vertical banner variant (`240x1200`, ratio `1:5`) for skyscraper ad/sidebar style placements.
- **Important symbols/config**:
  - PNG, RGBA, 8-bit/channel, non-interlaced.
  - Key chunks observed: `IHDR`, `sBIT`, `pHYs`, `tEXt(Software=www.inkscape.org)`, `IDAT`, `IEND`.
  - `pHYs`: `6086 x 6086` pixels/meter (~154.6 DPI).
  - MD5: `ffd1302b79810fdf2484010569d9fc9a`.
- **Dependencies**:
  - Inkscape-origin metadata present.
  - Likely generated from shared vector/layout source with other banner variants (inference).
- **Integration role**:
  - Present in artifact/research indexing; no explicit runtime references found.
- **Risks**:
  - **DPI mismatch** vs other two files (`~154.6` vs `~240`) may cause inconsistent physical-size interpretation in print or DPI-aware tooling.
  - Same binary/diff review constraints.
- **Study notes**:
  - If these are meant to be a coherent set, align `pHYs`/export DPI across variants during next regeneration pass.

