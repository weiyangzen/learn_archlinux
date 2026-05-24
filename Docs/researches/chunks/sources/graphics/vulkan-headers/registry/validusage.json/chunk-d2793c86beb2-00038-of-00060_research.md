## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00038-of-00060`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage ID (VUID) rules, primarily for `vkCmdDrawMeshTasksIndirect2EXT`, then transitioning into `vkCmdDrawMeshTasksIndirectEXT`. It encodes normative runtime constraints used by validation tooling and spec cross-linking (`page: "chapters/drawing.html"`).

### Important symbols/configuration
- Repeated schema pattern: `vuid`, `text`, `page`.
- Command scopes in this chunk:
  - `vkCmdDrawMeshTasksIndirect2EXT` (large rule set)
  - Start of `vkCmdDrawMeshTasksIndirectEXT`
- High-signal rule families present:
  - Descriptor heap mapping/addressing/alignment (`VK_DESCRIPTOR_MAPPING_SOURCE_*`, `*DescriptorAlignment`, valid `VkDeviceAddress` requirements).
  - Tensor descriptor constraints (`VK_DESCRIPTOR_TYPE_TENSOR_ARM`, `OpTypeTensorARM`, format/rank compatibility).
  - Dynamic state prerequisites before draw (`vkCmdSet*` lifetime/invalidated rules across viewport, scissor, depth/stencil/blend/sample/shading-rate/etc.).
  - Render pass and dynamic rendering compatibility (attachment formats, `viewMask`, read-only depth/stencil layouts, feedback loop rules).
  - Custom resolve path (`vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`) plus format/sample-count matching.
  - Shader object binding invariants (`VkShaderEXT`, stage linkage, mutually exclusive mesh vs vertex paths, independent sets flags).
  - Query restrictions (mesh shader query incompatibilities, transform feedback/primitives-generated limits).
  - Command validity basics (`commandBuffer` recording state, graphics-capable pool, render pass scope, not in video coding scope).

### Dependencies
- Depends on Vulkan feature bits, limits, and extensions (EXT/KHR/NV/AMD/ARM/QCOM/ANDROID/VALVE families shown heavily).
- Depends on SPIR-V semantic contracts (`OpTypeImage`, `OpImageWrite`, `OpTypeTensorARM`, execution modes).
- Depends on render-pass/dynamic-rendering state machine and prior command sequencing (`vkCmdSet*`, `vkCmdBind*`, `vkCmdBeginRendering`, `vkCmdBeginCustomResolveEXT`).

### Integration role
This data is effectively a machine-readable policy database for Vulkan conformance/validation. It links API calls to:
- feature/limit gating,
- object creation-time guarantees,
- command-buffer state preconditions,
- shader-interface compatibility constraints.

### Risks
- Extremely high combinatorial complexity; ordering-dependent rules are easy to violate in engine code.
- Subtle divergence between pipeline-based and shader-object-based paths increases maintenance burden.
- Descriptor heap/address rules introduce hard-to-debug memory/alignment faults if validation is bypassed.
- Extension-heavy logic can cause platform-specific regressions.
- This chunk ends mid-entry (`OpImageBlockMatchWindow...`), so downstream interpretation must account for incomplete context in this partial view.

### Study notes
- Group this chunk by enforcement category when studying: `descriptor/addressing`, `dynamic state`, `rendering compatibility`, `shader object contracts`, `queries`.
- Track “must have been called and not invalidated” rules as a per-command-buffer state checklist.
- For engine integration, prioritize automated state validation around:
  - dynamic rendering + custom resolve format/sample matching,
  - descriptor heap mapping address validity/alignment,
  - shader object stage/linking constraints.
