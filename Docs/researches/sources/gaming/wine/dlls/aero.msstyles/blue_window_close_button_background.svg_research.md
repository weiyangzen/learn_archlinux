# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_background.svg

Source group: `group-018462-60cad66a0beb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_17px.bmp`
- **Purpose**: Raster sprite for 17px “thumb up” trackbar handle states in the blue Aero theme.
- **Symbols/config**: BMP (`BM`) with 32-bit-style theme bitmap payload; filename encodes size (`17px`).
- **Dependencies/integration**: Paired with same-name SVG; likely consumed by Wine `aero.msstyles` resource mapping.
- **Risks**: SVG/BMP desync or wrong frame ordering can break hover/pressed/disabled visuals.
- **Study notes**: Treat as generated asset; edit SVG source first, then regenerate BMP.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_17px.svg`
- **Purpose**: Vector source for 17px trackbar thumb-up state strip.
- **Symbols/config**: `id="bitmap:17-32"`; stacked `path` shapes; key colors `#aeaeae`, `#3096fa`, `#2979ff`, white.
- **Dependencies/integration**: Source-of-truth for corresponding BMP in theme pipeline.
- **Risks**: Small coordinate/stroke-width changes can shift pixel snapping.
- **Study notes**: Vertical stacking suggests multiple UI states in one strip.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_22px.bmp`
- **Purpose**: 22px raster state strip for trackbar thumb-up.
- **Symbols/config**: Binary BMP counterpart to 22px SVG.
- **Dependencies/integration**: Used by msstyles theme loader for this DPI/size tier.
- **Risks**: Inconsistent scaling vs neighboring sizes causes mixed-DPI visual drift.
- **Study notes**: Keep frame count/order aligned with 17/28/33/44 variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_22px.svg`
- **Purpose**: Vector definition of 22px thumb-up states.
- **Symbols/config**: `id="bitmap:22-32"`; repeated polygonal thumb geometry; same blue/gray state palette.
- **Dependencies/integration**: Drives the 22px BMP artifact.
- **Risks**: Stroke-width (`.52917`) and offsets are sensitive to aliasing.
- **Study notes**: Pattern mirrors 17px file with resized geometry.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_28px.bmp`
- **Purpose**: 28px raster sprite strip for thumb-up trackbar states.
- **Symbols/config**: BMP binary, filename-scoped size variant.
- **Dependencies/integration**: Runtime asset for theme rendering at larger scale.
- **Risks**: Mismatch with SVG can silently regress only this size bucket.
- **Study notes**: Validate state boundaries when regenerating.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_28px.svg`
- **Purpose**: Vector source for 28px trackbar thumb-up strip.
- **Symbols/config**: `id="bitmap:28-32"`; three grouped plus two standalone state shapes.
- **Dependencies/integration**: Companion source to 28px BMP.
- **Risks**: Coordinate edits can alter hit look (tip alignment) across frames.
- **Study notes**: Same semantic state palette as smaller variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_33px.bmp`
- **Purpose**: 33px raster sprite for thumb-up states.
- **Symbols/config**: BMP theme asset, larger geometry.
- **Dependencies/integration**: Loaded where this specific control size is selected.
- **Risks**: Large binary; hard to review changes without image diff tooling.
- **Study notes**: Prefer deterministic regeneration from SVG.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_33px.svg`
- **Purpose**: Vector state-strip for 33px thumb-up handle.
- **Symbols/config**: `id="bitmap:33-32"`; scaled paths and stronger stroke widths (`.79375`).
- **Dependencies/integration**: Source for 33px BMP.
- **Risks**: Stroke/shape balance can diverge from other sizes if edited manually.
- **Study notes**: Keep proportions consistent with 28px/44px versions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_44px.bmp`
- **Purpose**: 44px raster sprite for largest thumb-up variant in this set.
- **Symbols/config**: BMP binary strip with many state frames.
- **Dependencies/integration**: High-size/DPI runtime theme asset.
- **Risks**: Biggest file; accidental corruption or truncation harder to catch in code review.
- **Study notes**: Verify frame cadence against SVG before shipping.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_up_44px.svg`
- **Purpose**: Vector master for 44px thumb-up strip.
- **Symbols/config**: `id="bitmap:44-32"`; same state colors, wider geometry and stroke `1.0583`.
- **Dependencies/integration**: Generates/defines 44px BMP look.
- **Risks**: Minor path edits become visible due to large rendered size.
- **Study notes**: Good reference for intended geometry at max scale.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_vertical.bmp`
- **Purpose**: Raster sprite for vertical trackbar thumb states.
- **Symbols/config**: 24-bit BMP payload; compact strip for 21px-wide control.
- **Dependencies/integration**: Paired with vertical SVG and loaded by trackbar vertical style mapping.
- **Risks**: 24-bit format may encode states differently than 32-bit peers; regeneration path must match.
- **Study notes**: Contains stacked rounded-rect states rather than pointed thumb shapes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_vertical.svg`
- **Purpose**: Vector source for vertical thumb state strip.
- **Symbols/config**: `id="bitmap:21-24"`; 5 rounded `rect` states; active state uses `#2979ff`.
- **Dependencies/integration**: Defines visual states for vertical sliders.
- **Risks**: Wrong y-order swaps normal/hot/pressed/disabled semantics.
- **Study notes**: Cleanest state-order template in this group.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_11px.bmp`
- **Purpose**: 11px raster icons for treeview expand/collapse.
- **Symbols/config**: Two icons stacked vertically in one BMP strip.
- **Dependencies/integration**: Consumed by treeview glyph resource mapping.
- **Risks**: Tiny size is highly sensitive to one-pixel shifts.
- **Study notes**: First frame appears “expand (+)”, second “collapse (−)” in SVG pair.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_11px.svg`
- **Purpose**: Vector source for 11px treeview plus/minus boxes.
- **Symbols/config**: `id="bitmap:11-24"`; two bordered squares (`#aeaeae`), plus on first, minus on second.
- **Dependencies/integration**: Model for corresponding BMP strip.
- **Risks**: Stroke width can overpower glyph at this size.
- **Study notes**: Canonical two-frame structure reused across larger sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_13px.bmp`
- **Purpose**: 13px raster expand/collapse strip.
- **Symbols/config**: Two-frame BMP in size-specific filename.
- **Dependencies/integration**: Treeview icon tier for slightly larger scale.
- **Risks**: Divergence from other sizes creates inconsistent icon weight.
- **Study notes**: Keep center alignment of plus/minus consistent.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_13px.svg`
- **Purpose**: Vector 13px expand/collapse source.
- **Symbols/config**: `id="bitmap:13-24"`; same structure, larger box and bar lengths.
- **Dependencies/integration**: Feeds 13px BMP generation/validation.
- **Risks**: Subpixel translations in `transform` can blur edges.
- **Study notes**: Good intermediate reference between 11 and 16px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_16px.bmp`
- **Purpose**: 16px raster expand/collapse state strip.
- **Symbols/config**: Two-frame BMP, thicker bars.
- **Dependencies/integration**: Used where 16px tree widgets are rendered.
- **Risks**: Binary-only diffs reduce reviewability.
- **Study notes**: Track plus-bar thickness parity with SVG (`0.52917` height).

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_16px.svg`
- **Purpose**: Vector 16px expand/collapse icons.
- **Symbols/config**: `id="bitmap:16-24"`; top frame plus, bottom minus.
- **Dependencies/integration**: Source pair for 16px BMP.
- **Risks**: Editing transform offsets can decenter glyph.
- **Study notes**: First size where horizontal bars become visibly thicker.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_18px.bmp`
- **Purpose**: 18px raster strip for treeview toggle glyphs.
- **Symbols/config**: Two-state BMP, medium-large icon set.
- **Dependencies/integration**: Mapped for 18px UI metrics.
- **Risks**: Frame ordering mistakes invert collapsed/expanded affordance.
- **Study notes**: Keep frame semantics identical across all sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_18px.svg`
- **Purpose**: Vector 18px expand/collapse source.
- **Symbols/config**: `id="bitmap:18-24"`; box `4.4979` units, plus only in first frame.
- **Dependencies/integration**: Companion for BMP and style resource IDs.
- **Risks**: Manual scaling without preserving stroke ratio harms consistency.
- **Study notes**: Transforms are explicit; easiest to script-check alignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_20px.bmp`
- **Purpose**: 20px raster treeview expand/collapse strip.
- **Symbols/config**: Two-frame BMP, larger box and bars.
- **Dependencies/integration**: Treeview resource for bigger control scaling.
- **Risks**: Inconsistent anti-aliasing vs adjacent sizes can look blurry.
- **Study notes**: Compare against 20px SVG for bar centering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_20px.svg`
- **Purpose**: Vector source for 20px treeview toggle.
- **Symbols/config**: `id="bitmap:20-24"`; uses near-identity matrix transforms; plus/minus bars sized `3.7042`.
- **Dependencies/integration**: Defines raster output and intended geometry.
- **Risks**: Slight matrix rounding (`.99999`) may affect pixel fit.
- **Study notes**: Good candidate for normalization if regenerating all sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_23px.bmp`
- **Purpose**: 23px raster expand/collapse strip.
- **Symbols/config**: Two-frame BMP with largest treeview size in this group.
- **Dependencies/integration**: Used by high-scale treeview rendering.
- **Risks**: Outlier size increases chance of untested visual regressions.
- **Study notes**: Verify icon visual weight vs 20px neighbor.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_23px.svg`
- **Purpose**: Vector 23px treeview toggle source.
- **Symbols/config**: `id="bitmap:23-24"`; bar thickness increases (`0.79375`) for clarity.
- **Dependencies/integration**: Paired source for BMP and style bitmap id.
- **Risks**: Thick bars can crowd border if offsets drift.
- **Study notes**: Largest treeview variant; useful reference for scaling rules.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_9px.bmp`
- **Purpose**: Smallest (9px) raster treeview expand/collapse strip.
- **Symbols/config**: Two-frame BMP with minimal pixel budget.
- **Dependencies/integration**: Used for compact treeview layouts.
- **Risks**: Any one-pixel edit materially changes icon legibility.
- **Study notes**: Must preserve hard-edged geometry, avoid anti-aliased blur.

### `sources/gaming/wine/dlls/aero.msstyles/blue_treeview_expand_collapse_9px.svg`
- **Purpose**: Vector source for 9px treeview toggle.
- **Symbols/config**: `id="bitmap:9-24"`; two bordered squares; plus in first, minus in second.
- **Dependencies/integration**: Baseline source for tiny-size BMP.
- **Risks**: Transform-free geometry is safer; avoid adding fractional offsets.
- **Study notes**: Best file to understand minimal-state semantics.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_caption.bmp`
- **Purpose**: Raster caption background strip (active/inactive-like variants) for blue window chrome.
- **Symbols/config**: 32-bit BMP, wide (`66px`) and two stacked rounded-caption panels.
- **Dependencies/integration**: Window frame theming resource in `aero.msstyles`.
- **Risks**: Hard to edit in binary; wrong separator line positions cause seams.
- **Study notes**: Appears to encode paired caption states with divider lines.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_caption.svg`
- **Purpose**: Vector source for window caption strip.
- **Symbols/config**: `id="bitmap:66-32"`; two rounded bars, top stroke `#909090`, lower stroke `#aeaeae`.
- **Dependencies/integration**: Defines active/inactive-like caption visuals and separators.
- **Risks**: Border radius/height edits can break titlebar/button alignment.
- **Study notes**: Distinct top/bottom stroke colors imply state differentiation.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_caption_sizing_template.bmp`
- **Purpose**: Raster template asset likely used for caption sizing/9-slice guidance.
- **Symbols/config**: 24-bit BMP with repetitive marker regions.
- **Dependencies/integration**: Works with `..._sizing_template.svg`; likely non-final visual resource.
- **Risks**: Misinterpreting as normal artwork could cause accidental styling changes.
- **Study notes**: Looks like structural template, not polished UI texture.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_caption_sizing_template.svg`
- **Purpose**: Vector template for caption sizing behavior.
- **Symbols/config**: `id="bitmap:66-24"`; outer border and thick white-stroked caption shapes/lines.
- **Dependencies/integration**: Probably aids slice/stretch definitions in theme tooling.
- **Risks**: Template/frame mismatch can distort stretched captions.
- **Study notes**: Keep dimensions synchronized with `blue_window_caption*` assets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_background.bmp`
- **Purpose**: Raster background strip for close button across multiple states.
- **Symbols/config**: 24-bit BMP; multi-frame vertical sprite.
- **Dependencies/integration**: Paired with close-button background SVG; used beneath close glyph assets.
- **Risks**: State order mismatch with glyph strip yields wrong color pairing.
- **Study notes**: Includes neutral gray and red danger-state frames.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_background.svg`
- **Purpose**: Vector state strip for close button backgrounds.
- **Symbols/config**: `id="bitmap:28-24"`; 8 rounded-rect frames; neutral (`#aeaeae`) and alert (`#ff1744`/`#d50000`) strokes.
- **Dependencies/integration**: Must align with 13px/19px close glyph state ordering.
- **Risks**: Any y-offset drift breaks frame-to-frame registration with glyph overlay.
- **Study notes**: Likely sequence: normal, hot, pressed, disabled for active/inactive groups.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_13px.bmp`
- **Purpose**: Raster 13px “X” glyph strip for close button states.
- **Symbols/config**: 32-bit BMP sprite; repeated cross glyph across multiple y-frames.
- **Dependencies/integration**: Overlaid on close-button background strip for full control rendering.
- **Risks**: Color/state mismatch versus background can reduce contrast/accessibility.
- **Study notes**: Keep frame count/order synchronized with background asset.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_13px.svg`
- **Purpose**: Vector source for 13px close “X” glyph states.
- **Symbols/config**: `id="bitmap:13-32"`; repeated path shape; colors `#aeaeae`, `#ff1744`, `#d50000`.
- **Dependencies/integration**: Companion to `...background.svg` and BMP output.
- **Risks**: Stroke/shape edits can make the “X” appear off-center at tiny size.
- **Study notes**: Same geometry reused across all states; only fill color changes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_19px.bmp`
- **Purpose**: Raster 19px close “X” glyph strip for larger titlebar buttons.
- **Symbols/config**: 32-bit BMP with multi-state stacked frames.
- **Dependencies/integration**: Must pair with 19px background/state mapping in theme engine.
- **Risks**: Large binary and many repeated frames make accidental edit detection hard.
- **Study notes**: Visual semantics mirror 13px version at larger scale.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_close_button_glyph_19px.svg`
- **Purpose**: Vector 19px close glyph state strip.
- **Symbols/config**: `id="bitmap:19-32"`; repeated `X` path, scaled from 13px logic; same neutral/red palette.
- **Dependencies/integration**: Source for 19px BMP; must align with button-background state order.
- **Risks**: If only one size is updated, mixed titlebar buttons look inconsistent across DPI tiers.
- **Study notes**: Good template for deriving additional close glyph sizes consistently.

