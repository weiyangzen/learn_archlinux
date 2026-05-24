# Research: sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_42px.svg

Source group: `group-018456-b928c3234841`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_32px.bmp`
- **Purpose**: Binary raster asset for the blue tooltip balloon stem at a 32px scale variant.
- **Important symbols/config**: BMP header (`BM`), 32-bit pixel format characteristics are visible (includes `BGRs` colorspace tag), suggesting an alpha-capable UI bitmap.
- **Dependencies**: Paired with [`blue_tooltip_ballon_stem_32px.svg`](sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_32px.svg) as its editable/source representation.
- **Integration role**: Runtime/packaged texture in `aero.msstyles` theme resources for Wine UI rendering.
- **Risks**: Opaque binary; hard to review in diffs. If regenerated with different rasterizer/settings, visual drift (anti-aliasing/alpha fringes) can occur.
- **Study notes**: Treat as generated artifact; verify against SVG via pixel-diff after regeneration.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_32px.svg`
- **Purpose**: Vector/pixel-grid source for the 32px tooltip balloon stem sprite strip.
- **Important symbols/config**:
  - `id="bitmap:32-32"`, `width="32"`, `height="192"`, `viewBox="0 0 8.467 50.799"`.
  - Extensive `<path>` list building pixel-aligned geometry (0.26459 unit steps).
  - Two key colors: `#fff` (fill/body) and `#aeaeae` (edge/outline shading).
  - Mirrored groups via `transform` (including `matrix(1 0 0 -1 ...)`) encode symmetric top/bottom variants.
- **Dependencies**: Standard SVG namespaces/metadata; downstream rasterization step produces the `.bmp`.
- **Integration role**: Authoritative editable asset controlling tooltip stem shape/outline for this size.
- **Risks**: Manual path edits are error-prone; tiny coordinate changes can break pixel alignment.
- **Study notes**: Understand as a multi-state strip (not a single icon); preserve transform symmetry when editing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_42px.bmp`
- **Purpose**: Binary raster asset for the 42px tooltip balloon stem variant.
- **Important symbols/config**: BMP binary with same structural signature pattern as 32px/53px variant (`BM`, `BGRs`), likely 32-bit UI bitmap.
- **Dependencies**: Generated/paired with [`blue_tooltip_ballon_stem_42px.svg`](sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_42px.svg).
- **Integration role**: Theme runtime resource used by Wine’s Aero msstyles rendering path.
- **Risks**: Binary-only review; potential mismatch with SVG if one is updated without regenerating the other.
- **Study notes**: Validate visual parity and dimensions against the SVG’s declared size strip.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_42px.svg`
- **Purpose**: Vector source for tooltip balloon stem at 42px scale.
- **Important symbols/config**:
  - `id="bitmap:42-32"`, `width="42"`, `height="252"`, `viewBox="0 0 11.113 66.674"`.
  - Same construction pattern as 32px file: dense pixel-step `<path>` elements and mirrored transform groups.
  - Color encoding remains `#fff` + `#aeaeae` for body/highlight vs border shading.
- **Dependencies**: SVG->BMP conversion pipeline in repo/theme build workflow.
- **Integration role**: Mid-size stem asset, preserving same style language as other scales.
- **Risks**: Scale-specific geometry means direct copy/paste from other sizes can introduce off-by-one artifacts.
- **Study notes**: Compare with 32px/53px to understand proportional scaling strategy and repeated motifs.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_53px.bmp`
- **Purpose**: Binary raster asset for the largest (53px) tooltip balloon stem variant.
- **Important symbols/config**: BMP binary blob with expected header signatures and likely alpha-capable pixel format.
- **Dependencies**: Companion source is [`blue_tooltip_ballon_stem_53px.svg`](sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_53px.svg).
- **Integration role**: Large-size runtime sprite resource in Aero msstyles.
- **Risks**: Largest bitmap amplifies rasterization differences and file-size overhead; hard to inspect changes meaningfully in text diffs.
- **Study notes**: Prefer regenerating deterministically from SVG and checking rendered UI at high DPI/scaling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_53px.svg`
- **Purpose**: Vector master for the 53px tooltip balloon stem strip.
- **Important symbols/config**:
  - `id="bitmap:53-32"`, `width="53"`, `height="315"`, `viewBox="0 0 14.024 83.342"`.
  - More complex than smaller variants: expanded path set and grouped transforms (`translate(...)`, mirrored `matrix(1 0 0 -1 ...)`) to encode multiple directional/edge cases.
  - Same color system (`#fff`, `#aeaeae`) maintaining consistent Aero tooltip look.
- **Dependencies**: SVG renderer/converter used to produce the BMP artifact.
- **Integration role**: High-size authoritative design source ensuring consistent stem appearance across size buckets.
- **Risks**: Complexity and repetition increase maintenance risk; accidental local edits can desynchronize mirrored halves.
- **Study notes**: Use scripted/layered editing or regeneration tooling; verify symmetry and state ordering after modifications.

