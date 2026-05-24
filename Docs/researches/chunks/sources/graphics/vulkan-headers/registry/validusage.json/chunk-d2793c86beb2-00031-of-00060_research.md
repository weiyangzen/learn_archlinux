## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00031-of-00060)

- **Purpose**
  - This chunk is a dense set of Vulkan Valid Usage entries (`vuid`, `text`, `page`) for draw-time validation, mainly for `vkCmdDrawIndexedIndirectCount` and the beginning of `vkCmdDrawIndirectByteCount2EXT`.
  - It encodes normative preconditions the validation ecosystem can consume (feature gates, required dynamic-state calls, attachment/pipeline compatibility, descriptor correctness, buffer constraints).

- **Important symbols/configuration**
  - **Primary command blocks:** `vkCmdDrawIndexedIndirectCount`, `vkCmdDrawIndirectByteCount2EXT`.
  - **Schema pattern:** per-command arrays of objects with `vuid` + human-readable rule text + spec anchor (`chapters/drawing.html`).
  - **Frequent rule families:**
    - Dynamic state lifecycle requirements (`vkCmdSet*` must be called and not invalidated).
    - Shader-object vs graphics-pipeline binding rules (`vkCmdBindShadersEXT`, stage completeness, `nextStage`, linked shader creation flags).
    - Dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats/counts, viewMask, custom resolve, `dynamicRenderingUnusedAttachments`).
    - Sample/rasterization consistency (`rasterizationSamples`, sample locations, mixed-sample constraints, shading-rate constraints).
    - Descriptor/heap mapping alignment and residency (`VK_DESCRIPTOR_MAPPING_SOURCE_*`, `bufferDescriptorAlignment`, `imageDescriptorAlignment`, etc.).
    - Indirect draw buffer/count constraints (`VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT`, offset/stride alignment, bounds, feature `drawIndirectCount`).
    - Format/feature capability checks for sampling/storage/image ops (including cubic/minmax/QCOM image-processing ops).

- **Dependencies**
  - Strong dependency on Vulkan feature bits, limits, extensions, and dynamic states (examples: `shaderObject`, `maintenance*`, `multisampledRenderToSingleSampled`, `VK_EXT_discard_rectangles`, `VK_NV_*`, `VK_QCOM_*`, `VK_ARM_*`).
  - Depends on SPIR-V semantic constraints (`OpTypeImage`, `OpImageWrite`, execution modes, input attachment indexing).
  - Cross-links to render-pass and dynamic-rendering structures (`VkRenderingInfo`, `VkPipelineRenderingCreateInfo`, `VkCustomResolveCreateInfoEXT`).

- **Integration role**
  - Acts as machine-readable validation rule source for Vulkan tooling and generated checks/messages.
  - Bridges API call recording state, pipeline/shader creation metadata, and runtime attachment/resource state into explicit conformance rules.

- **Risks**
  - **Combinatorial complexity:** many feature/extension intersections can cause implementation bugs in validators or engines.
  - **State invalidation hazards:** correctness depends on command-buffer-local ordering and invalidation semantics.
  - **Spec drift risk:** as extensions/features evolve, this JSON can quickly become stale or internally inconsistent if not regenerated in lockstep.
  - **Partial chunk caveat:** this excerpt starts/ends mid-rule block, so adjacent constraints may further qualify some conditions.

- **Study notes**
  - Best read by grouping VUIDs by topic rather than numeric order: dynamic state, shader object binding, dynamic rendering, descriptor mapping, and resource format/feature checks.
  - For engine work, create a per-draw “state completeness checklist” from these VUID families (dynamic calls made, attachments/pipeline formats matched, descriptor memory/layout valid).
  - For validator work, prioritize tests around edge intersections: shader objects + dynamic rendering + custom resolve + descriptor heap mappings.
