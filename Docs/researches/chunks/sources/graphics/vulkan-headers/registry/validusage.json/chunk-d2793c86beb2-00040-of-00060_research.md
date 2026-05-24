## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00040-of-00060)

### Purpose
This chunk is part of Vulkan’s machine-readable Valid Usage database. It records `VUID` rules for draw commands, primarily `vkCmdDrawMeshTasksIndirectCount2EXT`, with each rule carrying:
- `vuid` (stable validation ID),
- `text` (normative condition),
- `page` (spec chapter link, mostly `chapters/drawing.html`).

### Important symbols/configuration surfaced in this chunk
- Command keys: `vkCmdDrawMeshTasksIndirectCount2EXT` and start of `vkCmdDrawMeshTasksIndirectCountEXT`.
- Rule structure: JSON objects in a `core` array.
- Heavy feature/extension gating via:
- `shaderObject`, `robustBufferAccess`, `robustBufferAccess2`, `drawIndirectCount`.
- Dynamic rendering and custom resolve (`vkCmdBeginRendering`, `vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`).
- Descriptor buffer/heap mapping flags (`VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, `VK_DESCRIPTOR_MAPPING_SOURCE_*`).
- Broad dynamic-state prerequisites (`vkCmdSet*` calls required before draw based on enabled dynamic states).
- Mesh/task shader constraints and incompatibilities with legacy VS/TS/GS paths.
- Query-state exclusions (transform feedback/primitives generated/pipeline statistics masks).
- Vendor/extension-specific constraints (QCOM, NV, EXT, VALVE, ARM, ANDROID, KHR).

### Dependencies
- Depends on Vulkan spec feature model (enabled features/limits/extensions).
- Depends on command-buffer state tracking (bound pipeline/shaders, dynamic state lifetime, render pass mode).
- Depends on descriptor model in use (set-based vs descriptor buffer/heap mappings).
- Depends on resource metadata correctness (format features, sample counts, layout compatibility, address alignment/validity).

### Integration role
- Acts as source-of-truth input for validation layer rule generation and VUID lookups.
- Connects spec prose to runtime diagnostics: each condition is granular and command-scoped.
- Encodes cross-cutting compatibility checks between pipeline creation, draw-time state, and attachments.

### Risks and pitfalls
- Very high combinatorial complexity: small state mismatches can trigger many VUIDs.
- Descriptor heap/address mapping rules are error-prone (alignment, backing memory validity, protected-memory constraints).
- Dynamic rendering + custom resolve + shader object combinations create dense corner cases.
- Vendor-extension rules (QCOM/NV/ANDROID/ARM) can be easy to violate if portability assumptions are made.
- Similar-looking VUIDs differ by subtle preconditions; misclassification in tooling is a risk.

### Study notes
- Read by thematic clusters, not sequentially: descriptor residency/alignment, dynamic state prerequisites, render pass/dynamic rendering compatibility, query restrictions, mesh/task shader constraints.
- Track repeated pattern: “if state/feature X then `vkCmdSetY` must have been called and not invalidated”.
- For implementation/testing, build state-matrix tests around:
- pipeline vs shader-object path,
- classic render pass vs dynamic rendering,
- descriptor set path vs descriptor heap/buffer path,
- custom resolve on/off,
- extension/feature enabled vs disabled.
