# Research: sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_19px.bmp

Source group: `group-018461-d13d3e36ace1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_76px.bmp`
- **Purpose**: Raster asset for Aero-style trackbar thumb, left-pointing, large size (`76px` family).
- **Important data**: BMP header indicates 32-bit pixel data (`BI_BITFIELDS` style header present) and atlas-like vertical layout.
- **Dependencies**: Paired with same-name SVG source; consumed by Wine theming/msstyles resource pipeline.
- **Integration role**: Runtime bitmap used where vector source is pre-rendered/packed for theme drawing.
- **Risks / study notes**: Binary asset is hard to diff/review; must keep geometry/colors aligned with `blue_trackbar_thumb_left_76px.svg` to avoid visual regressions.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_76px.svg`
- **Purpose**: Vector master for left-pointing 76px thumb atlas.
- **Important symbols/config**: `id="bitmap:76-32"`, `width="76" height="220"`, multi-`path` stack with fills/strokes (`#fff`, `#2979ff`, `#3096fa`, `#aeaeae`) encoding visual states.
- **Dependencies**: Standard SVG + RDF metadata blocks; converted to matching BMP.
- **Integration role**: Canonical editable source controlling shape, stroke, and state styling for this thumb size.
- **Risks / study notes**: Coordinate or stroke-width edits can desync from raster output; state ordering must stay stable.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_19px.bmp`
- **Purpose**: Raster asset for right-pointing thumb, small size (`19px` family).
- **Important data**: 32-bit BMP, vertically packed state slices.
- **Dependencies**: Paired with `blue_trackbar_thumb_right_19px.svg`.
- **Integration role**: Theme runtime texture for this orientation/size.
- **Risks / study notes**: Small assets are sensitive to antialiasing/fringe artifacts after regeneration.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_19px.svg`
- **Purpose**: Vector definition for right-pointing 19px thumb states.
- **Important symbols/config**: `id="bitmap:19-32"`, mirrored construction via `transform="matrix(-1 0 0 1 ...)"`; same Aero color set.
- **Dependencies**: SVG metadata + downstream bitmap export.
- **Integration role**: Source-of-truth geometry for the 19px right thumb.
- **Risks / study notes**: Mirror transform mistakes can flip anchor/point direction incorrectly.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_25px.bmp`
- **Purpose**: Raster right-pointing thumb for 25px size tier.
- **Important data**: 32-bit BMP with stacked state visuals.
- **Dependencies**: Generated from corresponding SVG.
- **Integration role**: Size-specific runtime asset.
- **Risks / study notes**: Must preserve per-size consistency with 19/29/38/48/57/76 families.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_25px.svg`
- **Purpose**: Vector master for right-pointing 25px thumb.
- **Important symbols/config**: `id="bitmap:25-32"`, mirrored group transform, three white-outline state paths + blue active path.
- **Dependencies**: SVG toolchain/export path.
- **Integration role**: Editable state atlas source for this size.
- **Risks / study notes**: Minor viewBox/path edits can misalign exported bitmap slices.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_29px.bmp`
- **Purpose**: Raster right thumb at 29px size.
- **Important data**: 32-bit BMP, multi-state vertical atlas.
- **Dependencies**: Paired SVG.
- **Integration role**: Runtime themed control rendering.
- **Risks / study notes**: Binary diffs obscure intent; keep SVG/BMP synchronized.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_29px.svg`
- **Purpose**: Vector source for 29px right thumb.
- **Important symbols/config**: `id="bitmap:29-32"`, mirrored group plus translated sub-group; standard Aero stroke/fill palette.
- **Dependencies**: SVG rendering/export tooling.
- **Integration role**: Shape/state specification for export.
- **Risks / study notes**: Added transform complexity increases risk of off-by-one placement.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_38px.bmp`
- **Purpose**: Raster right thumb at 38px size.
- **Important data**: 32-bit BMP with larger atlas footprint.
- **Dependencies**: Companion SVG.
- **Integration role**: Mid-large DPI/size theme resource.
- **Risks / study notes**: Larger gradients/edges make aliasing mismatches more visible.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_38px.svg`
- **Purpose**: Vector definition for 38px right thumb.
- **Important symbols/config**: `id="bitmap:38-32"`, base paths plus mirrored grouped states; stroke widths `.52918`/`.26458`.
- **Dependencies**: SVG metadata + export pipeline.
- **Integration role**: Primary editable design artifact.
- **Risks / study notes**: Mixed stroke widths must remain intentional across states/sizes.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_48px.bmp`
- **Purpose**: Raster right thumb for 48px size.
- **Important data**: 32-bit BMP, tall atlas for multiple visual states.
- **Dependencies**: Derived from matching SVG.
- **Integration role**: Runtime asset for larger slider thumb rendering.
- **Risks / study notes**: File is large; regeneration noise can hide real visual changes.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_48px.svg`
- **Purpose**: Vector master for 48px right thumb.
- **Important symbols/config**: `id="bitmap:48-32"`, mirrored group shifted by `transform="matrix(-1 0 0 1 12.964 1.5879)"`.
- **Dependencies**: SVG tooling + theme asset build.
- **Integration role**: Controls geometry and per-state color/stroke for 48px bitmap output.
- **Risks / study notes**: Transform offsets are easy to break when editing manually.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_57px.bmp`
- **Purpose**: Raster right thumb at 57px size.
- **Important data**: 32-bit BMP, very tall multi-state raster atlas.
- **Dependencies**: Paired with SVG source.
- **Integration role**: High-size themed thumb resource.
- **Risks / study notes**: Large binary makes review difficult; prefer validating via rendered comparison.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_57px.svg`
- **Purpose**: Vector source for 57px right thumb states.
- **Important symbols/config**: `id="bitmap:57-32"`, larger stroke width `.79378`, mirrored grouped paths for alternate states.
- **Dependencies**: Export path to BMP.
- **Integration role**: Authoritative editable state layout for this size.
- **Risks / study notes**: Stroke scaling consistency across neighboring sizes (48/57/76) is key.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_76px.bmp`
- **Purpose**: Raster right thumb for largest listed size (`76px`).
- **Important data**: 32-bit BMP, large atlas with repeated state bands.
- **Dependencies**: Companion `right_76px.svg`.
- **Integration role**: Runtime asset for largest trackbar thumb rendering.
- **Risks / study notes**: High chance of accidental drift vs left/right symmetry if edited independently.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_right_76px.svg`
- **Purpose**: Vector master for right-pointing 76px thumb.
- **Important symbols/config**: `id="bitmap:76-32"`, mirrored composition and same 4-color Aero palette.
- **Dependencies**: SVG metadata + bitmap export.
- **Integration role**: Source for right-side large thumb atlas, complementing left variant.
- **Risks / study notes**: Ensure symmetry with `left_76px.svg` (only directional/mirror differences expected).

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_11px.bmp`
- **Purpose**: Raster upward-pointing thumb, 11px size.
- **Important data**: 32-bit BMP with vertical orientation and stacked state content.
- **Dependencies**: Paired `up_11px.svg`.
- **Integration role**: Theme asset for vertical trackbar orientation.
- **Risks / study notes**: Orientation-specific geometry can diverge from left/right families if not maintained together.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_11px.svg`
- **Purpose**: Vector source for 11px upward thumb.
- **Important symbols/config**: `id="bitmap:11-32"`, paths use vertical “point-up” layout; same Aero stroke/fill colors.
- **Dependencies**: SVG export to BMP.
- **Integration role**: Editable master for small up-direction thumb states.
- **Risks / study notes**: Small canvas magnifies rounding/coordinate precision issues.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_15px.bmp`
- **Purpose**: Raster upward thumb at 15px size.
- **Important data**: 32-bit BMP, larger than 11px variant with corresponding state atlas.
- **Dependencies**: Companion SVG source.
- **Integration role**: Runtime texture for medium-small up-direction thumb.
- **Risks / study notes**: Keep visual progression consistent with `up_11px` and right/left families.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_15px.svg`
- **Purpose**: Vector master for 15px upward thumb.
- **Important symbols/config**: `id="bitmap:15-32"`, vertical path stack; active fill `#2979ff`, outlines `#3096fa`/`#aeaeae`.
- **Dependencies**: SVG metadata and bitmap generation workflow.
- **Integration role**: Canonical source for this size/orientation state atlas.
- **Risks / study notes**: Any path/state reorder could break expected mapping in consuming theme resources.

