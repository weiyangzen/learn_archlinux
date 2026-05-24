### `sources/graphics/vulkan-headers/registry/validusage.json` (CHUNK `chunk-d2793c86beb2-00025-of-00060`)

**Purpose**
- This chunk is a dense slice of Vulkan Valid Usage statements (`vuid`, `text`, `page`) primarily for `vkCmdDrawIndirectCount2KHR`, then transitions into `vkCmdDrawIndirectCount`.
- It encodes normative validation rules used by tooling/docs/validation layers rather than executable API logic.

**Important symbols and configuration surfaced here**
- Command keys: `vkCmdDrawIndirectCount2KHR`, `vkCmdDrawIndirectCount`.
- Record schema per rule: `vuid` (stable ID), `text` (human-readable requirement), `page` (spec chapter link target, mostly `chapters/drawing.html`).
- Strong focus on dynamic graphics state prerequisites before draw:
  - `vkCmdSet*` requirements for viewport/scissor/line/depth/stencil/blend/sample/shading/discard/coverage/rasterization states.
- Heavy feature/extension gating:
  - Examples: `dynamicRenderingUnusedAttachments`, `drawIndirectCount`, `multisampledRenderToSingleSampled`, `colorWriteEnable`, `depthClipControl`, `VK_EXT_discard_rectangles`, `VK_NV_*`, `VK_QCOM_*`, shader object feature paths.
- Pipeline/shader-object compatibility rules:
  - Render pass/dynamic rendering format compatibility.
  - Shader stage binding completeness and mutual exclusions (vertex vs mesh/task paths).
  - Descriptor layout/push constant compatibility and descriptor-buffer residency.
- Resource format/layout capability rules:
  - Required `VkFormatFeature*` bits for filtering/atomic/storage/sample operations.
  - Image/view/layout matching and sample-count consistency constraints.

**Dependencies implied by this chunk**
- Vulkan core draw/rendering model plus many extensions across KHR/EXT/NV/AMD/QCOM/VALVE.
- Cross-links to feature bits, limits, and structs (e.g., `VkRenderingInfo`, `VkPipelineRenderingCreateInfo`, `VkCustomResolveCreateInfoEXT`, `VkMultisamplePropertiesEXT`).
- SPIR-V interface/operand constraints (`OpTypeImage`, `OpImageWrite`, execution modes, shader I/O compatibility).

**Integration role**
- Acts as machine-readable spec truth for per-command validation coverage.
- Likely consumed by:
  - Validation rule generation (mapping `vuid` -> check paths).
  - Documentation/renderers that show per-command valid-usage lists.
  - Conformance/testing pipelines that assert expected VUID behavior.

**Risks and pitfalls**
- Rule explosion and overlap: many near-duplicate dynamic-state VUIDs can cause missed or redundant checks.
- Feature-conditional branching complexity: incorrect gating can produce false positives/negatives.
- Mixed pipeline vs shader-object paths are easy to mis-handle.
- Dynamic rendering + custom resolve + attachment format/sample-count combinations are high-risk for subtle mismatches.
- Chunk boundaries show truncation (starts/ends mid-entry), so any parser/research pass must tolerate partial JSON fragments.

**Study notes**
- Group this command’s VUIDs by validation domain to reduce cognitive load:
  - Dynamic state lifetime/invalidation.
  - Render pass & dynamic rendering compatibility.
  - Attachment format/layout/sample-count constraints.
  - Descriptor/shader interface validity.
  - Extension-specific special cases.
- Build a matrix keyed by `(feature enabled?, shader object vs pipeline, dynamic state enabled?)` to reason about required `vkCmdSet*` calls.
- Track VUID families (`07xxx`, `08xxx`, `09xxx`, `11xxx`, `13xxx`) as rough thematic clusters when auditing coverage.
