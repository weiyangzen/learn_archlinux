# Research: sources/graphics/vulkan-validation-layers/docs/images/fine_grained_locking_image1.png

Source group: `group-021998-b7c4bda91bc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/docs/images/fine_grained_locking_image1.png`
- **Purpose**: First motivation figure in fine-grained-locking docs; shown as “DoomEternal CPU usage without validation” in [fine_grained_locking.md](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/docs/fine_grained_locking.md:18).
- **Important symbols/config**:
  - PNG, RGBA, 8-bit, non-interlaced.
  - Dimensions: **936×450**.
  - Chunks present: `IHDR`, `sRGB`, `gAMA`, `pHYs`, `IDAT`, `IEND`.
  - `pHYs` = 3779×3779 pixels/meter (~96 DPI), unit = meter.
  - Size: **124,382 bytes**.
- **Dependencies**:
  - Rendered by Markdown image syntax in docs.
  - Depends on standard PNG decoding (no unusual ancillary text chunks detected).
- **Integration role**:
  - Baseline visual context for performance comparison sequence (image1 → image2 → image3) in the fine-grained-locking narrative.
- **Risks**:
  - Binary asset; hard to diff/review semantically in PRs.
  - If recompressed/re-exported, visual deltas may be subtle but file-level diff will be large.
- **Study notes**:
  - No embedded `tEXt/iTXt/zTXt` metadata found; meaning/context lives in surrounding Markdown captions.
  - First image is largest of the three and dominates storage cost in this trio.

## FILE: `sources/graphics/vulkan-validation-layers/docs/images/fine_grained_locking_image2.png`
- **Purpose**: Second motivation figure; shown as “DoomEternal CPU usage WITH validation” in [fine_grained_locking.md](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/docs/fine_grained_locking.md:24).
- **Important symbols/config**:
  - PNG, RGBA, 8-bit, non-interlaced.
  - Dimensions: **948×438**.
  - Chunks present: `IHDR`, `sRGB`, `gAMA`, `pHYs`, `IDAT`, `IEND`.
  - `pHYs` = 3779×3779 pixels/meter (~96 DPI).
  - Size: **61,691 bytes**.
- **Dependencies**:
  - Consumed by same Markdown doc flow as image1/image3.
- **Integration role**:
  - Counterpart comparison image to visualize thread-wait impact when validation is enabled.
- **Risks**:
  - Same binary-maintenance risk as image1.
  - Narrative meaning is caption-driven; image reused without caption context could be misread.
- **Study notes**:
  - Resolution is close to image1, so layout consistency in rendered docs is likely intentional.

## FILE: `sources/graphics/vulkan-validation-layers/docs/images/fine_grained_locking_image3.png`
- **Purpose**: Third figure; shown as “DoomEternal wait locations” in [fine_grained_locking.md](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/docs/fine_grained_locking.md:31), supporting discussion of `ValidationObject::validation_object_mutex`.
- **Important symbols/config**:
  - PNG, RGBA, 8-bit, non-interlaced.
  - Dimensions: **733×322**.
  - Chunks present: `IHDR`, `sRGB`, `gAMA`, `pHYs`, `IDAT`, `IEND`.
  - `pHYs` = 3779×3779 pixels/meter (~96 DPI).
  - Size: **27,525 bytes**.
- **Dependencies**:
  - Referenced by the same doc section and interpreted with adjacent text.
- **Integration role**:
  - Localizes the bottleneck after the broad CPU-usage comparison from image1/image2.
- **Risks**:
  - Smallest image; readability risk if rendered/scaled down in narrow doc layouts.
  - Binary-only updates may obscure whether analytical meaning changed.
- **Study notes**:
  - All three images share matching color/profile-style chunks (`sRGB`, `gAMA`, `pHYs`), suggesting consistent export settings.

