## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00024-of-00060`)

### Purpose
This chunk is a dense valid-usage rule block for Vulkan draw-indirect paths, mainly:
- `vkCmdDrawIndirect`
- `VkDrawIndirectCommand`
- `VkDrawIndirectCount2InfoKHR`
- `vkCmdDrawIndirectCount2KHR`

It encodes normative constraints as VUID-tagged JSON entries (`vuid`, `text`, `page`), mostly mapped to `chapters/drawing.html`.

### Important Symbols / Configuration
- Core schema pattern: object key → `core` array of rule objects.
- Rule identity: `VUID-*` strings (stable IDs for validation/spec linking).
- Heavy dynamic-state requirements (`vkCmdSet*` must be called, not invalidated).
- Frequent gates on:
  - features (`dynamicRenderingUnusedAttachments`, `robustBufferAccess`, `multiDrawIndirect`, etc.)
  - limits (`maxDrawIndirectCount`, alignment limits, attachment/sample constraints)
  - extensions (`VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, `VK_ANDROID_*`, etc.)
- Strong coupling between current dynamic state values and allowed draw behavior.

### Dependencies
- Depends on Vulkan spec concepts and objects: render pass/dynamic rendering, pipeline creation metadata, shader objects, descriptor sets/buffers/heaps, image/buffer format features, SPIR-V execution/interface rules.
- Cross-references many structs and commands (`VkPipelineRenderingCreateInfo`, `vkCmdBeginRendering`, `vkCmdSetVertexInputEXT`, `vkCmdBindShadersEXT`, etc.).

### Integration Role
- Functions as machine-readable validation policy for command/struct usage.
- Likely consumed by validation tooling/spec pipelines to map runtime checks to exact VUID diagnostics.
- Serves as the authoritative condition matrix tying API state, feature bits, and extension behavior to legality of draw calls.

### Risks
- Extremely high conditional complexity; easy for engines/layers to miss edge combinations.
- Dynamic-state lifetime/invalidation ordering is a major failure source.
- Feature/extension interaction risk (especially dynamic rendering + custom resolve + shader objects + descriptor heaps).
- Parser/tooling fragility risk due to very long free-text conditions and frequent new VUID additions.
- This chunk is partial (starts/ends mid-entry), so local interpretation can miss nearby prerequisite context.

### Study Notes
- Best read by thematic clusters, not linearly:
  1. Dynamic-state prerequisites before `vkCmdDrawIndirect`
  2. Dynamic rendering attachment/pipeline format compatibility
  3. Shader object vs graphics pipeline binding invariants
  4. Vertex input/topology/restart constraints
  5. Indirect buffer/count address alignment, protection, and usage flags
  6. Descriptor heap/address-mapping alignment and residency rules
- For implementation work, build a rule-index by command + feature gate + required prior `vkCmdSet*` call to avoid scattered logic.
