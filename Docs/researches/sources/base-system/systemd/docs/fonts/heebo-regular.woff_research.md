# Research: sources/base-system/systemd/docs/fonts/heebo-regular.woff

Source group: `group-008424-24f3d9057d84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/docs/fonts/heebo-bold.woff`

**Purpose**
- Bundled webfont asset (WOFF wrapping TrueType outlines) for systemd documentation UI typography.
- Provides the **bold** style of the Heebo family for deterministic rendering without relying on host-installed fonts.

**Important symbols/configuration**
- SFNT tables present: `head`, `hhea`, `maxp`, `OS/2`, `cmap`, `glyf`, `loca`, `hmtx`, `name`, `post`, plus shaping/positioning tables `GDEF`, `GPOS`, `GSUB`.
- `name` table key entries:
  - Family: `Heebo`
  - Subfamily: `Bold`
  - Full name: `Heebo Bold`
  - PostScript name: `Heebo-Bold`
  - Version: `2.002`
  - License string points to **SIL OFL 1.1**.
- `OS/2`:
  - `usWeightClass=700` (bold)
  - `usWidthClass=5` (normal width)
  - `fsType=0` (installable embedding allowed)
- Metrics/shape envelope:
  - `numGlyphs=464`
  - `unitsPerEm=2048`
  - BBox: `xMin=-1010`, `yMin=-803`, `xMax=1888`, `yMax=2146`

**Dependencies**
- Consumed by browser font stack via CSS `@font-face` in docs styling (not shown in this work item, but this file is a passive dependency of that CSS).
- Runtime dependency is browser WOFF/TrueType support.

**Integration role**
- Paired with regular face to provide weight differentiation in docs headings/emphasis while keeping same family metrics profile.
- Supports offline/local docs builds by vendoring font bits in-tree.

**Risks**
- Binary artifact is non-diff-friendly; provenance/security review is harder than text sources.
- Only WOFF provided (no WOFF2 in this item), potentially larger transfer size.
- Font licensing obligations must remain documented when redistributed.
- If CSS weight mapping is wrong, browsers may synthesize bold from regular or vice versa.

**Study notes**
- Table layout is consistent with a hinted TrueType webfont; hinting metadata references `ttfautohint`.
- Presence of `GDEF/GPOS/GSUB` indicates real shaping/positioning support beyond bare glyph maps.


### FILE: `sources/base-system/systemd/docs/fonts/heebo-regular.woff`

**Purpose**
- Companion bundled webfont asset for the **regular** Heebo face used by systemd docs.

**Important symbols/configuration**
- Same core table set as bold (`head/hhea/maxp/OS2/cmap/glyf/...` + `GDEF/GPOS/GSUB`).
- `name` table key entries:
  - Family: `Heebo`
  - Subfamily: `Regular`
  - Full name: `Heebo Regular`
  - PostScript name: `Heebo-Regular`
  - Version: `2.002`
  - Same SIL OFL 1.1 license reference.
- `OS/2`:
  - `usWeightClass=400` (regular)
  - `usWidthClass=5`
  - `fsType=0`
- Metrics/shape envelope:
  - `numGlyphs=464`
  - `unitsPerEm=2048`
  - BBox: `xMin=-887`, `yMin=-687`, `xMax=1881`, `yMax=2146`

**Dependencies**
- Same as bold: CSS/font-face wiring in docs and browser font loading support.

**Integration role**
- Base body-text and default-weight face for docs; combines with `heebo-bold.woff` for consistent family-based weight switching.
- Keeping both weights in same family avoids cross-family reflow artifacts.

**Risks**
- Same binary supply-chain and reviewability concerns as bold.
- Missing/incorrect CSS `font-weight` mapping can cause fallback/synthetic rendering.
- WOFF-only delivery may be suboptimal for bandwidth compared with WOFF2.

**Study notes**
- Near-identical structure and glyph count to bold confirms intentional same-family pairing.
- Small metadata/outline deltas between files are expected for weight-specific drawing and metrics.

