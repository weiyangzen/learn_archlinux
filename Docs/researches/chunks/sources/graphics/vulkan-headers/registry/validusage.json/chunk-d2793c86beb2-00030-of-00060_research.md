## File: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86...`)

### Purpose
This chunk is a dense slice of Vulkan valid-usage rules for draw commands, mainly transitioning from `vkCmdDrawIndexedIndirectCount2KHR` into `vkCmdDrawIndexedIndirectCount`. It encodes normative constraints used by validation tooling and spec generation.

### Important Symbols / Configuration
- Record shape is consistent: `vuid`, `text`, `page`.
- VUID namespaces in this chunk are dominated by:
  - `VUID-vkCmdDrawIndexedIndirectCount2KHR-*`
  - `VUID-vkCmdDrawIndexedIndirectCount-*`
- Rule content heavily references:
  - Dynamic state setup/lifetime requirements (`vkCmdSet*` must be called and not invalidated).
  - Shader object vs graphics pipeline binding requirements.
  - Dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats/counts, `viewMask`).
  - Custom resolve path (`vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`).
  - Feature/extension gates (`dynamicRenderingUnusedAttachments`, `maintenance*`, `VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, `VK_ARM_*`).

### Dependencies
- Spec chapters/anchors in `chapters/drawing.html`.
- Cross-object dependencies: pipeline creation structs, shader creation flags, descriptor layouts/heaps, render-pass state, attachment/image formats/sample counts.
- Feature/property dependencies from physical-device limits/features (e.g., robust access, multiview, shading rate, descriptor alignment limits).

### Integration Role
- This data is effectively the rule database for runtime/API validation logic (especially command-time draw validation).
- VUID IDs provide stable keys for diagnostics and conformance reporting.
- The chunk shows how one command’s validation is assembled from many orthogonal subsystems: rasterization, descriptors, shader interfaces, dynamic rendering, and extension-specific behavior.

### Risks
- High complexity and overlap: many rules differ only by feature toggles or binding model (pipeline vs shader object), making validator implementation error-prone.
- State-lifetime hazards: many requirements depend on “last set and not invalidated,” which is easy to mis-track.
- Extension combinatorics: NV/QCOM/EXT/ARM paths can create edge-case regressions if capability checks are incomplete.
- Partial-chunk risk: this view ends mid-rule (`pipelineFragmentShadingRate...`), so conclusions for that tail section are incomplete.

### Study Notes
- Best read strategy: group rules by theme, not by raw order.
  - Dynamic state prerequisites
  - Attachment/rendering compatibility
  - Shader-object/pipeline exclusivity and stage topology rules
  - Descriptor/heap/address alignment and robustness rules
  - Vendor/extension-specific constraints
- For tooling, parse VUIDs into structured categories (`command`, `subject`, `numeric id`) to support diffing and regression tests across spec updates.
