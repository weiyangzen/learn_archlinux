# Research: sources/graphics/vulkan-loader/docs/images/loader_device_chain_app.png

Source group: `group-021906-22edb8da50f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-loader/docs/images/high_level_loader.png`

**Purpose**
- High-level architecture diagram for Vulkan loader docs; visually introduces the stack (application, loader, layers, drivers, VkConfig) in the Overview section.
- Embedded at [LoaderInterfaceArchitecture.md:63](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/docs/LoaderInterfaceArchitecture.md:63).

**Important symbols/configuration**
- PNG RGBA, non-interlaced, `1385x609`, 8-bit/color.
- PNG chunks: `IHDR(1), pHYs(1), tEXt(1), IDAT(24), IEND(1)`.
- `pHYs=3779x3779 px/m` (~96 DPI), `tEXt Software=www.inkscape.org`.

**Dependencies**
- Referenced by Markdown via relative image path.
- Source-of-truth likely SVG at [images/svgs/high_level_loader.svg](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/docs/images/svgs/high_level_loader.svg) (contains Inkscape export filename metadata).

**Integration role**
- Serves as the entry visualization for architecture comprehension before detailed loader/layer/driver behavior.
- Works with surrounding prose in the “Overview”/“The Loader” sections.

**Risks**
- Diagram can drift from text if architecture terms change but PNG isn’t re-exported.
- Raster format limits readability/editability vs SVG for future updates and localization.

**Study notes**
- When validating architecture docs, compare this PNG against the SVG and nearby overview text to catch conceptual drift.
- If updating, edit SVG first, then export PNG to preserve current docs links.


### FILE: `sources/graphics/vulkan-loader/docs/images/loader_device_chain_app.png`

**Purpose**
- Diagram showing optimized application device call chain when using `vkGetDeviceProcAddr` (loader bypass in most device-call scenarios).
- Embedded at [LoaderApplicationInterface.md:153](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/docs/LoaderApplicationInterface.md:153) under call-chain optimization discussion.

**Important symbols/configuration**
- PNG RGBA, non-interlaced, `1022x111`, 8-bit/color.
- PNG chunks: `IHDR(1), pHYs(1), tEXt(1), IDAT(5), IEND(1)`.
- `pHYs=3779x3779 px/m` (~96 DPI), `tEXt Software=www.inkscape.org`.

**Dependencies**
- Tied to adjacent companion diagrams in same section (`loader_instance_chain.png`, `loader_device_chain_loader.png`) for comparative narrative.
- Likely generated from [images/svgs/loader_device_chain_app.svg](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/docs/images/svgs/loader_device_chain_app.svg).

**Integration role**
- Supports the performance/dispatch explanation: app-resolved device pointers can skip loader indirection.
- Reinforces the follow-up note that some functions still require loader trampoline/terminator handling.

**Risks**
- If loader interception exceptions evolve, this diagram can become semantically stale.
- Thin, wide raster layout (`1022x111`) may degrade in some rendered contexts (scaling/compression in external viewers).

**Study notes**
- Review this diagram together with nearby `vkGetInstanceProcAddr` vs `vkGetDeviceProcAddr` text and the “exceptions” note.
- Keep synchronization with the SVG and sibling call-chain images to avoid contradictory flow depiction.

