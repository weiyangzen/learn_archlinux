# Research: sources/gaming/wine/dlls/user32/resources/oic_shield.ico

Source group: `group-019551-d0c9862e7993`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/resources/oic_note.svg`
- **Purpose**: Source SVG for the `OIC_NOTE`-style stock icon (blue circular badge with an “i” glyph), with multi-size assets in one sheet.
- **Important symbols/config**: `id="icon:<size>-<bpp>"` image slots (`16/32/48`, `4/8/32` bpp), gradient defs (`linearGradient3306`, `radialGradient3293`), and vector groups (`g3310`, `g870`) used for higher-quality scalable renderings.
- **Dependencies**: SVG/Inkscape structure, base64 PNG payloads embedded via `xlink:href`, and Wine resource tooling that consumes these assets.
- **Integration role**: Likely canonical editable source paired with ICO output for `user32` stock icon resources.
- **Risks**: Mixed raster+vector content can drift between variants; many duplicated gradient/ID definitions increase maintenance complexity.
- **Study notes**: IDs suggest a size/bit-depth matrix; some entries are transparent `rect` placeholders (`icon:32-32`, `icon:48-32`, `icon:256-32`) while vector groups appear to supply the real 32-bit quality path.

## `sources/gaming/wine/dlls/user32/resources/oic_ques.ico`
- **Purpose**: Compiled ICO container for the question/help stock icon.
- **Important symbols/config**: Binary icon directory with multiple image entries (small/medium/large sizes and multiple color depths, plus PNG-compressed large payload).
- **Dependencies**: Windows ICO format decoder path in Wine/resource consumers.
- **Integration role**: Runtime-compatible bitmap icon fallback/distribution artifact corresponding to `oic_ques.svg`.
- **Risks**: Binary-only diffs are hard to review; easy for SVG and ICO to go out of sync.
- **Study notes**: Contains very large embedded PNG chunk(s), indicating modern high-color/high-resolution icon variants inside the ICO.

## `sources/gaming/wine/dlls/user32/resources/oic_ques.svg`
- **Purpose**: Editable SVG source for the question/help icon (blue circle + “?” glyph).
- **Important symbols/config**: `icon:<size>-<bpp>` embedded PNG tiles; vector groups (`g3510`, `g3499`, `g5359`) with path-based question mark; gradient stack (`radialGradient3432`, `linearGradient3473`, etc.).
- **Dependencies**: Inkscape-authored SVG conventions and embedded base64 PNGs.
- **Integration role**: Source-of-truth artwork used to produce/validate the ICO variants.
- **Risks**: Repeated defs (`5361/5367`, `5363/5369`, etc.) can obscure which gradient is actually used; multiple rendering paths require consistency checks.
- **Study notes**: Similar template to `oic_note.svg`, but glyph path geometry differs for the question symbol.

## `sources/gaming/wine/dlls/user32/resources/oic_sample.ico`
- **Purpose**: ICO artifact for the “sample” stock icon set.
- **Important symbols/config**: Multi-entry ICO (16/32/48/256-class variants, multiple bpp); includes PNG-compressed icon data blocks.
- **Dependencies**: ICO decoding and resource-loading behavior in Wine/user32 paths.
- **Integration role**: Deployed icon binary corresponding to `oic_sample.svg`.
- **Risks**: Large opaque binary payload; palette/alpha behavior differences across bit depths may produce subtle visual mismatches.
- **Study notes**: Header bytes indicate several depth variants; this file appears to package both legacy BMP-style and PNG-style icon images.

## `sources/gaming/wine/dlls/user32/resources/oic_sample.svg`
- **Purpose**: SVG source for the “sample” icon (window/panel-like UI symbol), including multi-size resource slots.
- **Important symbols/config**: Gradients for panel body/highlight/shadow (`linearGradient2871`, `2868`, `2904` + radial shadows), embedded PNGs by `icon:<size>-<bpp>`, vector groups for 32/48/256 rendering (`g2910`, `g976`).
- **Dependencies**: Inkscape metadata and SVG gradient pipeline.
- **Integration role**: Maintained master artwork for generating ICO and maintaining visual consistency.
- **Risks**: Complex gradient/shadow layering can render differently across toolchains; duplicated defs increase accidental-edit risk.
- **Study notes**: Uses explicit shadow geometry and highlight strips; more UI-rectilinear composition than the circular note/question icons.

## `sources/gaming/wine/dlls/user32/resources/oic_shield.ico`
- **Purpose**: ICO container for shield/security stock icon.
- **Important symbols/config**: Multiple sizes and depths (including 8/24/32-bpp style entries) plus PNG payload for larger variants.
- **Dependencies**: ICO parser/renderer behavior in Wine and consumers of stock shield icon resources.
- **Integration role**: Runtime bitmap resource paired with `oic_shield.svg`.
- **Risks**: Binary editability/review difficulty; potential mismatch with SVG if regenerated partially.
- **Study notes**: Appears to include both classic palette and truecolor/alpha variants for compatibility.

## `sources/gaming/wine/dlls/user32/resources/oic_shield.svg`
- **Purpose**: SVG source for shield icon with explicit licensing/provenance metadata.
- **Important symbols/config**: Metadata credits (`Jakub Steiner`, source URL, CC0 dedication), gradients for shield body and left red field (`linearGradient14780`, `linearGradient11494`, `radialGradient3209`), and multi-size representation via embedded PNGs + vector groups (`layer1`, scaled clones).
- **Dependencies**: Inkscape/SVG rendering; embedded raster tiles.
- **Integration role**: Master visual asset for stock shield icon and ICO consistency.
- **Risks**: Mixed-license provenance is clear here (good), but duplicated gradient IDs with suffixed copies can cause confusion in edits.
- **Study notes**: Unlike the other files, this one carries rich creator/license metadata inline, useful for compliance tracking during resource updates.

