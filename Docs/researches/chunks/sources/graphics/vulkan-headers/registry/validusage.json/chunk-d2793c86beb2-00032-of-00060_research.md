## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00032-of-00060)

### Purpose
This chunk is a slice of Vulkan’s generated valid-usage database mapping draw commands to VUID rules. It primarily covers:
- Tail of `vkCmdDrawIndirectByteCount2EXT` constraints.
- Start of `vkCmdDrawIndirectByteCountEXT` (`core` rule list).

Each rule entry has:
- `vuid`: stable validation ID.
- `text`: normative “must” condition.
- `page`: spec location (`chapters/drawing.html`).

### Important symbols/configuration in this chunk
- Command keys: `vkCmdDrawIndirectByteCount2EXT`, `vkCmdDrawIndirectByteCountEXT`.
- Rule schema: `{ "vuid", "text", "page" }` inside per-command arrays.
- Strong focus on dynamic-state prerequisites (`vkCmdSet*` calls must have occurred and not been invalidated).
- Heavy gating by features/extensions and runtime state:
  - Feature bits (`depthClamp`, `geometryStreams`, `dynamicRenderingUnusedAttachments`, etc.).
  - Extension-specific states (`VK_EXT_conservative_rasterization`, `VK_NV_*`, `VK_QCOM_*`, etc.).
  - Shader-object vs graphics-pipeline binding modes.
- Transform feedback specifics for `*ByteCount2EXT` tail:
  - Counter/range alignment and buffer usage requirements.
  - `vertexStride` bounds/multiples.
  - Render pass / command-buffer scope constraints.

### Dependencies
Rules reference and depend on:
- Vulkan object/state model: render pass or dynamic rendering, pipeline/shader binding, descriptor binding modes.
- SPIR-V semantics: `OpTypeImage`, `OpImageWrite`, `OpExecutionMode`, attachment/input interface matching.
- Physical-device features/limits/properties queries.
- Descriptor buffer / descriptor heap mapping extensions and alignment limits.
- Image/view/format feature capability bits.

### Integration role
This file chunk acts as machine-readable normative input for validation/reporting pipelines:
- Associates failures with exact VUIDs.
- Enables tooling to enforce command-specific preconditions across many feature combinations.
- Serves as a spec-linked source of truth for diagnostics and conformance checks.

### Risks / complexity hotspots
- Very high combinatorial complexity from interacting dynamic states, feature flags, and extension paths.
- Easy-to-miss ordering/lifetime issues (“must have been called and not invalidated”).
- Shader object path adds many parallel constraints vs classic pipeline path.
- Dynamic rendering + custom resolve + attachment format matching introduces brittle compatibility matrices.
- Descriptor heap mapping rules include strict alignment/address validity constraints that are error-prone.

### Study notes
- Treat this as a rule graph, not a flat list: many VUIDs are conditional on prior state decisions.
- Group VUIDs by theme when reviewing:
  - Dynamic-state initialization/invalidation.
  - Attachment/rendering compatibility.
  - Descriptor model (sets vs descriptor buffers/heaps).
  - Shader stage topology consistency.
- The chunk is truncated mid-entry (`...vkCmdSetFragmentShadin`), so full interpretation of the final rule requires adjacent chunk context.
