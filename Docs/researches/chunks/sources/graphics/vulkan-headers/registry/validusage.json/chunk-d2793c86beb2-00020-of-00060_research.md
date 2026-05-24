### CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00020-of-00060`)

**Purpose**
- This chunk is a machine-readable slice of Vulkan Valid Usage statements (`vuid`, `text`, `page`) for draw commands.
- It captures normative constraints for command recording/execution, mostly for `vkCmdDrawIndexed`, then transitions into `vkCmdDrawMultiEXT`.

**Important symbols / configuration in this chunk**
- **Schema pattern:** objects with `vuid`, human-readable `text` (HTML-marked), and `page` (mostly `chapters/drawing.html`).
- **Command scopes present:**
  - Tail of `vkCmdDrawIndexed` rule list.
  - Start of `vkCmdDrawMultiEXT` `"core"` rule list.
- **High-density rule themes:**
  - Dynamic state requirements (`vkCmdSet*` must be called and not invalidated).
  - Shader object vs graphics pipeline compatibility and required stage bindings.
  - Feature/extension gating (`maintenance*`, `dynamicRenderingUnusedAttachments`, `shaderObject`, many EXT/KHR/NV/QCOM/ARM features).
  - Dynamic rendering / attachment format/sample-count compatibility.
  - Descriptor validity paths: classic descriptor sets, descriptor buffers, descriptor heaps/mappings.
  - Resource usage/layout hazards, feedback loops, protected/unprotected memory constraints.

**Dependencies (explicit in content)**
- Vulkan command/state ecosystem: `vkCmdBindShadersEXT`, `vkCmdSet*`, `vkCmdBeginRendering`, `vkCmdBeginCustomResolveEXT`.
- Vulkan feature bits, limits, and extension-specific flags/types (`VkPhysicalDeviceLimits`, `VkPipeline*CreateInfo`, `VkRenderingInfo`, `VkCustomResolveCreateInfoEXT`, etc.).
- SPIR-V interface constraints (`OpTypeImage`, `OpImageWrite`, execution modes, stage interface matching).

**Integration role**
- This chunk functions as authoritative rule data for VUID-driven validation and diagnostics for draw commands.
- The VUID granularity suggests direct mapping to runtime validation errors/warnings and conformance checks in tooling that consumes `validusage.json`.

**Risks / sharp edges**
- **Parser fragility:** `text` contains HTML tags/entities (`&#8217;`, embedded `<div>/<ul>`), requiring robust sanitization before display/search.
- **Condition explosion:** many nested “if feature/state/extension…” clauses increase chance of incorrect rule selection in downstream validators.
- **Cross-state coupling risk:** correctness depends on tracking dynamic-state lifetime/invalidation across command buffer history.
- **Extension combinatorics:** mixed vendor/extensions (NV/QCOM/ARM/EXT/KHR) can create blind spots if consumer tools filter incompletely.

**Study notes**
- Treat these entries as **data rules**, not procedural code; indexing by `vuid` and command name is key.
- For comprehension, cluster by domains:
  1. Dynamic state preconditions.
  2. Shader/pipeline/stage binding coherence.
  3. Dynamic rendering + attachment format/sample matching.
  4. Descriptor model (sets vs buffers vs heaps) and address/alignment rules.
  5. Memory protection and feedback-loop hazards.
- Watch the transition boundary here: `vkCmdDrawIndexed` ends and `vkCmdDrawMultiEXT` begins, which is useful for chunk stitching across adjacent segments.
