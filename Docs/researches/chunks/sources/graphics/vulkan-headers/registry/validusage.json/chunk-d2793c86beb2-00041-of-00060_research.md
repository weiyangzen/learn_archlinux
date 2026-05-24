## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00041-of-00060`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage rules for `vkCmdDrawMeshTasksIndirectCountEXT`. It encodes normative constraints as machine-readable entries (`vuid`, `text`, `page`) used to map spec requirements to validation behavior and documentation.

### Important Symbols / Configuration
- **Primary command scope:** `vkCmdDrawMeshTasksIndirectCountEXT`
- **Record shape:** objects with:
  - `vuid`: unique rule ID (e.g., `VUID-vkCmdDrawMeshTasksIndirectCountEXT-...`)
  - `text`: full normative requirement (HTML-annotated)
  - `page`: mostly `chapters/drawing.html`
- **High-density rule domains in this chunk:**
  - Descriptor validity/layout compatibility and descriptor buffer/descriptor heap rules
  - Shader object vs graphics pipeline binding invariants
  - Dynamic state preconditions (`vkCmdSet*` must-have-been-called rules)
  - Render pass + dynamic rendering compatibility (attachments, formats, sample counts, viewMask, custom resolve)
  - Extension/feature-gated constraints (QCOM/NV/EXT/ARM/KHR/ANDROID)
  - Robustness, protected memory, alignment/device-address, query restrictions, multiview/tile/per-tile constraints

### Dependencies
- **Spec anchor ecosystem:** heavy references to feature flags, limits, and structs (`Vk*`, `OpType*`, `VkDynamicState`, etc.) defined elsewhere in Vulkan spec/registry.
- **Extension coupling:** many rules are conditional on extension features (`VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, `VK_ARM_*`, etc.).
- **Consumer tooling dependency:** validators/docs generators must correctly parse embedded HTML entities/links inside `text`.

### Integration Role
This data likely feeds:
- Vulkan validation layer rule mapping (VUID-based diagnostics),
- spec cross-linking/document generation,
- conformance/traceability systems that connect runtime errors to exact VUID text.

The chunk shows how one command accumulates a very large matrix of conditional checks spanning pipelines, shaders, descriptors, and render-pass state.

### Risks
- **Rule drift risk:** text and VUIDs can change across spec versions; downstream hardcoded mappings can stale.
- **Parsing fragility:** HTML tags/entities in `text` can break naive JSON/text consumers.
- **Combinatorial complexity:** many feature-conditional rules increase chances of missed checks or contradictory assumptions in custom tooling.
- **Partial-chunk context loss:** this chunk starts/ends mid-stream, so nearby structural context (array/object boundaries) must be validated against adjacent chunks.

### Study Notes
- Best read by **category**, not linearly:
  1. Descriptor/binding residency & alignment
  2. Shader object vs pipeline mode rules
  3. Dynamic state lifetime requirements
  4. Dynamic rendering + attachment format/sample compatibility
  5. Extension-specific image/sampler ops (QCOM/NV/etc.)
- Track VUID prefixes to build mental groups quickly (`None-*`, `dynamicRenderingUnusedAttachments-*`, `sampleLocations*`, `customResolve-*`, etc.).
- For implementation work, prioritize rules that directly map to command-buffer state machine checks and feature-gated branches.
