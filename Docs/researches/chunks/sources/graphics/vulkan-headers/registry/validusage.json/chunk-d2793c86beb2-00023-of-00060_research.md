## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00023-of-00060`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage ID (VUID) rules, primarily for `vkCmdDrawIndirect2KHR`, then transitioning into `vkCmdDrawIndirect`.  
It encodes machine-readable validation constraints used by tooling/layers/docs to enforce legal draw-call state.

### Important symbols/configuration in this chunk
- Repeated schema pattern:  
  - `vuid`: unique rule key (e.g., `VUID-vkCmdDrawIndirect2KHR-...`)  
  - `text`: normative “must” constraint  
  - `page`: doc source (`chapters/drawing.html`)
- Major state clusters covered:
  - Dynamic state preconditions and lifetime (`must have been called`, `not subsequently invalidated`)
  - Dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats, `VK_FORMAT_UNDEFINED`)
  - Custom resolve flow (`vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`)
  - Shader object vs pipeline binding requirements (`vkCmdBindShadersEXT`, stage combinations, linked-stage flags)
  - Multisampling/sample-locations consistency (`rasterizationSamples`, sample mask, attachment sample counts)
  - Feature/extension-gated behavior (`VK_EXT_*`, `VK_NV_*`, `VK_KHR_*`, `VK_QCOM_*`, etc.)
  - Descriptor validity and descriptor-buffer/heap mapping alignment & address constraints
  - Render pass/subpass and feedback-loop access restrictions

### Dependencies and cross-links
- Depends heavily on:
  - Feature bits (e.g., `dynamicRenderingUnusedAttachments`, `robustBufferAccess`, `shaderObject`, `coverageReductionMode`)
  - Extension-specific commands/states (`vkCmdSet*` families across EXT/NV/KHR/QCOM)
  - Object creation metadata (pipeline dynamic states, shader creation flags, image/buffer format features)
- Strong coupling to:
  - Dynamic state tracking model (`current value`, invalidation rules)
  - SPIR-V interface/typing constraints (input locations, `OpTypeImage`, execution modes)

### Integration role
This is validation-source data, not executable logic.  
Consumers (validation layers, spec generation, conformance tooling) ingest these VUID entries to:
- map runtime state to concrete error IDs,
- produce precise diagnostics,
- keep command-specific rule sets synchronized with spec wording.

### Risks / maintenance concerns
- Extremely high combinatorial complexity; small wording/feature interactions can cause false positives/negatives in validators.
- Many mutually conditioned rules (feature on/off + dynamic state on/off + shader/pipeline path) are regression-prone.
- Partial/chunked processing risk: this chunk starts and ends mid-rule, so standalone parsing without outer JSON context will break.
- Vendor-extension density increases risk of stale handling when extensions evolve.

### Study notes
- Best way to read: group VUIDs by command + subsystem (dynamic state, rendering attachments, descriptors, shader objects) instead of linear order.
- Pay special attention to repeated idiom:  
  “state enabled in pipeline/shader object + rasterizer discard/state predicate => corresponding `vkCmdSet*` must be recorded and valid”.
- For implementation/testing, build state-matrix tests around:
  - `vkCmdBeginRendering` vs legacy render pass paths,
  - shader object path vs graphics pipeline path,
  - custom resolve present/absent,
  - attachment format/sample-count agreement rules.
