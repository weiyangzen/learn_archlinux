# Research: sources/gaming/wine/dlls/shell32/resources/update.svg

Source group: `group-019461-b2762cf02acc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/resources/update.svg`

**Purpose**
- Source art for the Shell32 “update” icon set, laid out as a multi-size canvas (`632x272`) containing 256/48/32/16 variants.

**Important symbols/config**
- `defs` contains reusable gradients (`linearGradient5190`, `radialGradient5200`, etc.) and many scaled clones (`*-3`, `*-5`, `*-0`).
- `rect` markers like `id="icon:256-32"`, `icon:48-32`, `icon:32-32`, `icon:16-32` define icon slots.
- Core motif is a starburst badge plus down-arrow path (`rect4610*` ids).
- Includes embedded raster fallbacks/previews via multiple `<image xlink:href="data:image/png;base64,...">`.

**Dependencies**
- SVG renderer features: gradients, transforms, `xlink:href`, path fills/strokes, embedded PNG decoding.

**Integration role**
- Acts as editable master for generating/maintaining `.ico` assets used by Wine `shell32` resource pipeline.

**Risks**
- Heavy duplication of gradient definitions increases maintenance cost.
- Vector and embedded PNG variants can drift visually if only one side is edited.
- Uses older `xlink:*` style; future tooling may warn/deprecate.

**Study notes**
- The icon sheet pattern (`icon:<size>-32` ids + embedded PNG blobs) repeats across Shell32 resource SVGs; useful for batch tooling.


## `sources/gaming/wine/dlls/shell32/resources/users.ico`

**Purpose**
- Compiled multi-image Windows icon for the “users/people” Shell32 resource.

**Important symbols/config**
- ICO header starts with standard `00 00 01 00` and indicates multiple images (`0A` entries).
- Directory includes common sizes (notably 48/32/16 and likely 256) and mixed formats/bit depths.
- Payload includes PNG-compressed images (visible `PNG` signatures) plus classic bitmap-style icon entries.

**Dependencies**
- Windows/Wine icon loader parsing ICO directory + per-entry image format.
- Alpha-channel handling for 32-bit entries and fallback for lower bit depths.

**Integration role**
- Runtime consumable icon used directly by shell UI where `.svg` is not used.

**Risks**
- Binary asset is hard to diff/review.
- Easy for `.ico` to become stale relative to `users.svg`.
- Multi-depth entries can render inconsistently if one subimage is outdated.

**Study notes**
- Presence of both PNG and lower-depth entries suggests compatibility targeting across icon code paths.


## `sources/gaming/wine/dlls/shell32/resources/users.svg`

**Purpose**
- Vector master for “users/people” icon family, with full-size plus scaled variants in one sheet.

**Important symbols/config**
- Large `defs` block with many gradients and cloned IDs (`*-0`, `*-6`, etc.) for differently scaled copies.
- Slot markers: `icon:256-32`, `icon:48-32`, `icon:32-32`, `icon:16-32`.
- Main composition uses two user silhouettes with layered ellipses/paths and shadow gradients.
- Embedded PNG images included for 48/32/16 sections.

**Dependencies**
- SVG features: radial/linear gradients, transforms, opacity layering, `xlink:href` references.
- Metadata includes creator/source/license (CC0-style public domain dedication).

**Integration role**
- Primary editable source that visually defines the users icon theme before ICO packaging.

**Risks**
- High gradient duplication and transformed clones are error-prone.
- Embedded PNGs can mismatch vector updates.
- Complex layering makes small visual regressions hard to catch without rendering tests.

**Study notes**
- Naming pattern (`path####`, gradient clones) implies Inkscape-generated structure; scripted cleanup/refactor would need ID-preservation care.


## `sources/gaming/wine/dlls/shell32/resources/video.ico`

**Purpose**
- Compiled multi-size Windows icon for “video/multimedia” Shell32 usage.

**Important symbols/config**
- ICO header indicates 10 images.
- Contains large PNG block(s) and additional bitmap/icon entries for smaller sizes/legacy depths.
- Includes typical 48/32/16 family and likely 256-size representation.

**Dependencies**
- ICO decoding in shell32/Wine, including alpha transparency and size selection logic.

**Integration role**
- Final runtime icon consumed by shell components that request video-related stock icon.

**Risks**
- Binary-only reviewability; regressions hidden without image extraction.
- Potential divergence from `video.svg` master.
- Mixed-format entries can create per-size rendering mismatches.

**Study notes**
- Similar packaging pattern to `users.ico`; likely produced from corresponding SVG sheet plus raster export steps.


## `sources/gaming/wine/dlls/shell32/resources/video.svg`

**Purpose**
- Vector source for “video” icon family (disc/media object with stand/shadow), arranged as multi-size sheet.

**Important symbols/config**
- `defs` contains base gradients (`linearGradient7087`, `linearGradient7079`) and repeated scaled variants (`*-5`, `*-9`, etc.).
- Slot IDs: `icon:256-32`, `icon:48-32`, `icon:32-32`.
- Main 256 composition: large ellipses + detailed front-face features + base shadow/stand paths.
- Embedded PNG blobs for smaller icon variants.

**Dependencies**
- SVG rendering stack with gradients/transforms/opacities and embedded PNG support.

**Integration role**
- Editable canonical artwork feeding generated ICOs and small-size raster variants for shell resources.

**Risks**
- Many duplicated defs and near-identical gradient copies increase accidental inconsistency risk.
- Hybrid vector+raster sheet can desync across sizes.
- Inkscape-style autogenerated IDs reduce readability for manual edits.

**Study notes**
- This file follows the same “single sheet for multiple icon sizes + base64 PNG previews” convention as other Shell32 resource SVGs, enabling consistent export workflows.

