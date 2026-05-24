## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (bytes `4718592-4980736`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage statements (VUIDs), primarily for `vkCmdDraw` and then a large block for `vkCmdDrawIndexed`. It encodes machine-readable validation rules that tie command legality to feature bits, dynamic state setup, pipeline/shader configuration, attachment formats, and descriptor usage.

### Important symbols / configuration
- **Primary command keys**: `vkCmdDraw`, `vkCmdDrawIndexed` under `"core"`.
- **Rule identifiers**: `vuid` strings (e.g., `VUID-vkCmdDraw-...`, `VUID-vkCmdDrawIndexed-...`) are stable handles used by validation tooling and spec diagnostics.
- **Rule payload fields**:
  - `text`: normative “must/must not” condition.
  - `page`: mostly `chapters/drawing.html` (spec cross-reference anchor target).
- **High-signal feature/config families in this chunk**:
  - Dynamic rendering and custom resolve (`vkCmdBeginRendering`, `vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`, `dynamicRenderingUnusedAttachments`).
  - Shader-object-era constraints (`VkShaderEXT`, stage-binding rules, independent sets flags).
  - Massive **dynamic state preconditions** (`vkCmdSet*` calls required before draw).
  - Descriptor model split: classic descriptor sets vs descriptor buffers / descriptor heaps / mapping sources.
  - Attachment/sample compatibility (formats, sample counts, view masks, depth/stencil read-only layouts).
  - Extension-heavy constraints: QCOM image processing ops, NV mixed samples/shading-rate paths, EXT sample locations, ARM tensor descriptors, micromap/ray query constraints.

### Dependencies
- **Spec anchors and structs**: references to many Vulkan structs/enums/features (`VkRenderingInfo`, `VkPipelineRenderingCreateInfo`, `VkFormatFeature*`, `VkDynamicState`, etc.).
- **Extension surface**: extensive coupling to EXT/KHR/NV/QCOM/AMD/ARM feature sets.
- **Consumer dependency**: validation engines/spec tooling rely on these VUID entries to produce precise runtime errors and compatibility checks.

### Integration role
This chunk functions as declarative validation data driving draw-call legality checks. It bridges:
1. API state transitions (`vkCmdSet*`, render-pass begin mode, pipeline binds),
2. feature enablement/limits,
3. shader interface/resource contracts,
4. attachment/format/sample compatibility.

It is central to enforcing correctness for advanced rendering paths (dynamic rendering, shader objects, descriptor heaps, specialized extension behavior).

### Risks / maintenance concerns
- **Rule explosion and overlap**: many closely related VUIDs increase risk of contradictory or stale conditions across features.
- **Feature-interaction fragility**: combinations of dynamic states + extensions + shader objects are easy to mis-specify.
- **Anchor drift risk**: `text` embeds many spec links/anchors; spec refactors can desync references.
- **Partial chunk boundary**: starts/ends mid-stream (truncated at tail), so nearby surrounding context and complete rule groups are not fully visible in this excerpt.

### Study notes
- Read by **constraint clusters** rather than linearly:
  1. Dynamic rendering/custom resolve compatibility.
  2. Descriptor validity path (sets vs descriptor buffers/heaps).
  3. Dynamic state “must call vkCmdSetX” prerequisites.
  4. Attachment/sample/format matching rules.
- Track VUIDs by prefix (`vkCmdDraw` vs `vkCmdDrawIndexed`) to map validation messages back to command families quickly.
- For implementation/debugging, build a checklist from VUID families: feature enabled? required dynamic state set? pipeline/shader creation flags compatible? attachment formats/sample counts aligned?
