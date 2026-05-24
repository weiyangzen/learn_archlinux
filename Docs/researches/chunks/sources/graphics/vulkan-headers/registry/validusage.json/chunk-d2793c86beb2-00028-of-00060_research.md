## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (partial)

### Purpose
This chunk is part of the Vulkan valid-usage registry: structured rule entries (`vuid`, `text`, `page`) describing command-time correctness constraints.  
Visible focus is `vkCmdDrawIndexedIndirect2KHR` tail and a large `vkCmdDrawIndexedIndirect` rule set.

### Important symbols / configuration in this chunk
- `vuid`: Stable rule identifier (e.g., `VUID-vkCmdDrawIndexedIndirect-...`) used for traceable validation/reporting.
- `text`: Human-readable normative constraint text with feature/extension/state conditions.
- `page`: Spec location, mostly `chapters/drawing.html`.
- High-frequency command/state symbols:
  - Draw commands: `vkCmdDrawIndexedIndirect2KHR`, `vkCmdDrawIndexedIndirect`.
  - Dynamic state setters: many `vkCmdSet*` requirements (viewport/scissor/depth/stencil/blend/rasterization/sample/shading-rate/etc).
  - Shader binding models: graphics pipeline vs `VkShaderEXT` shader objects.
  - Rendering models: render pass compatibility plus dynamic rendering (`vkCmdBeginRendering`, attachment format/count/multisample/custom resolve rules).
  - Descriptor models: descriptor sets, descriptor buffers, descriptor heaps/mappings, residency, address/alignment constraints.
  - Extension/feature gates: heavy use of `VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, `VK_ARM_*`, and feature booleans (`robustBufferAccess`, `dynamicRenderingUnusedAttachments`, `shadingRateImage`, etc.).

### Dependencies visible from content
- Vulkan spec feature/limit namespaces (`features-*`, `limits-*`).
- Vulkan extension-specific types and commands (e.g., QCOM image processing ops, NV viewport/discard/coverage states, EXT descriptor heap mapping, ARM tensor descriptors).
- SPIR-V semantics (`OpTypeImage`, `OpExecutionMode`, image/sample/write ops) tightly coupled to runtime validation rules.

### Integration role (from observable structure)
- Acts as machine-readable normative input for tools that need VUID-indexed rule text and spec links.
- Enables per-command validation coverage across core + extension behavior without duplicating prose elsewhere.

### Risks / maintenance concerns
- Extremely high rule density for one command; easy to miss interactions between dynamic state, feature gates, and shader/pipeline modes.
- Extension growth increases overlap and subtle contradictions (especially around dynamic rendering, descriptor mapping, and mixed sample behavior).
- Rule text is condition-heavy; parser/consumer logic must preserve conjunctions exactly.
- This is a partial chunk ending mid-entry, so local interpretation must avoid assuming completeness.

### Study notes
- Best read by rule families:
  - Resource/format feature checks.
  - Descriptor validity/residency/mapping.
  - Dynamic state lifetime (“must have been called and not invalidated”).
  - Render pass vs dynamic rendering compatibility.
  - Feature/extension-gated exceptions.
- For onboarding/debugging, index by `vuid` prefix + command + state domain (e.g., `sampleLocations`, `dynamicRenderingUnusedAttachments`, `descriptor mapping`).
- Expect frequent updates in this zone as new extensions add draw-time constraints.
