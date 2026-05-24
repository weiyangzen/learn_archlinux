## CHUNK: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00015-of-00060`)

### Purpose
This chunk is a rules dataset for Vulkan validation, mapping API commands/structs to **Valid Usage IDs (VUIDs)** and human-readable constraints. It covers heavy portions of `queries`, `clears`, and `copies` behavior.

### Important symbols/configuration
- Top-level keys are command/struct names like `vkCmdCopyQueryPoolResults`, `vkCmdWriteTimestamp2`, `vkCmdClearColorImage`, `vkCmdCopyBuffer`, `vkCmdCopyImage`, `VkCopyImageInfo2`.
- Each entry contains a `core` array of rule objects:
  - `vuid`: stable rule identifier (e.g., `VUID-vkCmdCopyBuffer-size-00115`)
  - `text`: normative constraint text
  - `page`: spec chapter reference (e.g., `chapters/queries.html`, `chapters/clears.html`, `chapters/copies.html`)
- Strong presence of extension/feature-gated constraints:
  - KHR: synchronization2, maintenance*, video, address commands
  - INTEL: performance API/profiling objects
  - AMD: GPA session/sampling interfaces
  - Dynamic rendering, protected memory, multiview, multi-planar formats

### Dependencies
- Depends on Vulkan spec taxonomy: handle validity, queue capabilities, image/buffer usage flags, memory binding, layout states, feature bits, extension enablement.
- Text references many Vulkan enums/structs/functions that validators/tooling must already model (e.g., `VkImageSubresourceRange`, `VkBufferCopy2`, `VK_FORMAT_FEATURE_*`, `vkGetPerformanceParameterINTEL`).

### Integration role
- Serves as machine-readable input for validation/error reporting layers and tooling that emit VUID-tagged diagnostics.
- Enables consistent linkage between runtime checks and spec chapter anchors.
- Supports both legacy and newer `2`/KHR command variants (`vkCmdCopyBuffer` vs `vkCmdCopyBuffer2`, `vkCmdCopyImage` vs `vkCmdCopyImage2`).

### Risks
- High rule duplication across legacy/new command variants can drift if generation/sync is imperfect.
- Feature/extension cross-conditions are dense; easy for consumers to mis-handle gating logic.
- This is a partial chunk ending mid-entry (`VkCopyImageInfo2`), so any local analysis must avoid assuming completeness.

### Study notes
- Useful way to study: group constraints by pattern, not by command name:
  - Handle validity/common-parent
  - Recording/renderpass/video-scope state
  - Queue-family capability requirements
  - Resource usage/layout/binding requirements
  - Format/aspect compatibility (especially depth/stencil/color and multi-planar)
  - Protected vs unprotected memory rules
- `vkCmdCopyImage`/`vkCmdCopyImage2` sections are especially dense and encode many edge cases (maintenance features, queue-specific depth/stencil copy feature bits, block alignment, type/layer/depth interactions).
