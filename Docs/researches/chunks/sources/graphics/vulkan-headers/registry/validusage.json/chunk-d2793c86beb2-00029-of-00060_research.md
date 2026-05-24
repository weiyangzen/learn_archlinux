## File: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00029-of-00060`)

**Purpose**
- This chunk is a dense slice of Vulkan Valid Usage ID (VUID) rules, primarily for:
  - `vkCmdDrawIndexedIndirect`
  - `VkDrawIndexedIndirectCommand`
  - `vkCmdDrawIndexedIndirectCount2KHR`
- It encodes machine-readable normative constraints (`vuid`, `text`, `page`) used to tie API behavior to spec-enforced validation.

**Important symbols/configuration in this chunk**
- Command/struct keys: `vkCmdDrawIndexedIndirect`, `VkDrawIndexedIndirectCommand`, `vkCmdDrawIndexedIndirectCount2KHR`.
- Rule identity: `VUID-*` strings (e.g., `VUID-vkCmdDrawIndexedIndirect-...`), which are stable handles for validation errors.
- Context anchors in rule text:
  - Dynamic rendering: `vkCmdBeginRendering`, `VkRenderingInfo`, `dynamicRenderingUnusedAttachments`, `dynamicRenderingLocalRead`.
  - Custom resolve: `vkCmdBeginCustomResolveEXT`, `VkCustomResolveCreateInfoEXT`.
  - Shader object path vs pipeline path: many rules bifurcate depending on `shaderObject` usage.
  - Dynamic state lifecycle: many “must have been called and not subsequently invalidated” constraints.
  - Descriptor models: classic descriptor sets vs descriptor buffers/heaps (`VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, descriptor mapping source enums).
  - Extension/feature gating across many vendor/core features (`QCOM`, `NV`, `EXT`, `KHR`, `ARM`, Android external format).

**Dependencies**
- Heavy dependency on Vulkan feature flags, limits, extension enablement, and pipeline creation metadata.
- Cross-references to many Vulkan structs/enums (formats, sample counts, shader stages, image view compatibility, descriptor alignment limits).
- Depends on render-pass/dynamic-rendering state tracking and dynamic state command ordering semantics.

**Integration role**
- Acts as declarative validation spec data: downstream tooling/layers can map runtime state to specific VUID diagnostics.
- Provides canonical wording/conditions linked to spec chapter pages (`chapters/drawing.html`), enabling consistency between spec text and emitted validation messages.
- This section specifically covers indexed-indirect draw correctness across pipeline state, descriptors, attachments, and extension-specific behaviors.

**Risks / maintenance concerns**
- Extremely high combinatorial complexity (feature × extension × dynamic state × shader/pipeline mode), increasing risk of missed or misapplied checks.
- Similar near-duplicate rules (especially dynamic-state and attachment-format/sample-count variants) can cause drift or inconsistent enforcement.
- Vendor/extension-heavy paths (QCOM/NV/ARM/ANDROID) are easy to regress when core logic changes.
- Chunk boundaries cut mid-entry at both start and end, so local analysis can miss neighboring conditions or full rule continuity.

**Study notes**
- Best read by thematic clusters, not sequentially:
  1. Attachment format/sample compatibility (dynamic rendering + custom resolve).
  2. Dynamic state prerequisites and invalidation lifetime.
  3. Descriptor validity/residency/alignment (set-based vs buffer/heap-based).
  4. Shader interface/type compatibility (vertex input, sampled/storage image typing).
  5. Extension-specific constraints (QCOM image processing, NV mixed samples, Android external format).
- For implementation/research, build a matrix keyed by:
  - `isShaderObject`, `isDynamicRendering`, `hasCustomResolve`, enabled feature/extension bits, and active dynamic states.
- Track VUID coverage tests per cluster; this chunk is ideal for targeted validation test generation rather than manual line-by-line reasoning.
