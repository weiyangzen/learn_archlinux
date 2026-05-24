## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86...00034`)
### Purpose
This chunk is a dense slice of Vulkan Valid Usage IDs (VUIDs) for mesh draw commands, mainly `vkCmdDrawMeshTasksNV`, and the beginning of `vkCmdDrawMeshTasksIndirectNV`. It encodes machine-readable validation rules used by tooling/layers and spec generation.

### Important Symbols / Configuration
- Command keys: `vkCmdDrawMeshTasksNV`, `vkCmdDrawMeshTasksIndirectNV`.
- Rule fields: `vuid`, `text`, `page` (`chapters/drawing.html`).
- Heavy use of dynamic-state gates: `VK_DYNAMIC_STATE_*` plus “must have been called and not invalidated”.
- Feature/extension gating patterns:
  - Core features: `dynamicRenderingUnusedAttachments`, `multisampledRenderToSingleSampled`, `depthClamp`, `colorWriteEnable`, etc.
  - Extensions: `VK_EXT_sample_locations`, `VK_EXT_discard_rectangles`, `VK_NV_clip_space_w_scaling`, `VK_NV_framebuffer_mixed_samples`, `VK_EXT_shader_object`, etc.
- Shader-object vs pipeline dual-path constraints (`vkCmdBindShadersEXT` path vs bound graphics pipeline path).

### Dependencies
- Depends on Vulkan feature flags, extension enablement, pipeline creation metadata, rendering state, and current dynamic state values.
- Cross-references many Vulkan structs/properties (`VkPipelineRenderingCreateInfo`, `VkCustomResolveCreateInfoEXT`, `VkPhysicalDevice*Properties`, descriptor mapping sources, attachment formats/sample counts).
- Tied to SPIR-V behavior constraints (input attachments, image ops, atomic usage, descriptor bounds, shader execution termination).

### Integration Role
- Acts as canonical validation input for mesh-shader draw-time correctness checks.
- Bridges static pipeline/shader creation choices with runtime command buffer state (dynamic state lifetime, render pass/dynamic rendering compatibility, descriptor residency/layout, attachment format/sample matching).
- Provides conformance-critical checks for advanced paths: custom resolve, external format downsample, shader objects, descriptor heap mappings, and per-tile/per-layer rendering rules.

### Risks
- Extremely high combinatorial complexity; easy to violate when mixing shader objects, dynamic rendering, and optional extensions.
- Subtle state-lifetime hazards: many rules require a specific `vkCmdSet*` call before draw and not invalidated afterward.
- Format/sample/attachment mismatch rules are strict and differ based on feature bits (especially `dynamicRenderingUnusedAttachments` and custom resolve).
- Descriptor heap/address mapping rules introduce alignment/residency/bounds failure modes that are hard to debug.
- Query/renderpass restrictions for mesh tasks (active query types, stage composition, render-pass context) can cause non-obvious validation errors.

### Study Notes
- Read these VUIDs by category rather than linearly:
  1. Dynamic-state prerequisites (`vkCmdSet*` presence + lifetime).
  2. Dynamic rendering compatibility (viewMask, attachment formats/counts, custom resolve).
  3. Sample count/rasterization coupling.
  4. Shader object binding rules vs classic pipeline rules.
  5. Descriptor/heap/SPIR-V access correctness.
- Build a checklist for mesh draw setup: bound stages, required dynamic states, attachment/sample consistency, descriptor model (sets vs descriptor buffers/heaps), and active query/pass constraints.
- For debugging, map validation errors by VUID prefix (`074xx`, `089xx`, `11xxx`, etc.) to subsystem (dynamic state, rendering formats, descriptor heap mapping).
