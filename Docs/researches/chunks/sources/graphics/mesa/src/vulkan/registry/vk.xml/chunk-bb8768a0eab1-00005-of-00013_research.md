## `vk.xml` Chunk Notes (`chunk-bb8768a0eab1-00005-of-00013`)

**Purpose**
- This chunk is a large registry segment defining Vulkan `type` metadata (mostly `struct`, plus some `union`/`handle`) for many extensions/vendors, then transitions into core token definitions (`API Constants`) and base enum tables (`VkImageLayout`, `VkDescriptorType`, etc.).
- It encodes schema used for header/code/spec generation rather than runtime logic.

**Important symbols/configuration**
- Common schema attributes used heavily: `structextends`, `returnedonly`, `requiredlimittype`, `alias`, `allowduplicate`, `optional`, `len`, `noautovalidity`, `externsync`.
- Repeated feature/property pattern: `VkPhysicalDevice*Features*` (enable bits) + `VkPhysicalDevice*Properties*` (limits/capabilities).
- Notable clusters in this chunk:
  - Apple interop (`VkExportMetal*EXT`, `VkImportMetal*EXT`, `IOSurface`).
  - Robustness/fault/reporting (`VkPipelineRobustness*`, `VkDeviceFault*`).
  - Swapchain/present maintenance and scaling (`VkSurfacePresent*`, `VkSwapchainPresent*`).
  - Shader/pipeline evolution (`VkShaderCreateInfoEXT`, descriptor-buffer/heap mappings, shader object features).
  - Vendor AI/ML/data-graph/tensor additions (`*ARM`, `*QCOM`, `*AMDX`, `*NV`, `*VALVE`, `*OHOS`, `*QNX`).
  - Device-address command family (`VkDeviceAddressRangeKHR`, `Vk*2InfoKHR` command structs).
- Constants block introduces canonical limits/macros such as `VK_UUID_SIZE`, `VK_MAX_DESCRIPTION_SIZE`, `VK_WHOLE_SIZE`, `VK_QUEUE_FAMILY_*`.

**Dependencies**
- Depends on previously defined Vulkan base types (`VkStructureType`, `VkBool32`, flag types, handles) and platform/native types (`MTLDevice_id`, `IOSurfaceRef`, `OHNativeWindow`, `_screen_buffer`).
- Depends on extension enum values via `values="VK_STRUCTURE_TYPE_*"` and descriptor/flag enums referenced in members.
- Unions (`VkResourceDescriptorDataEXT`, `VkDescriptorMappingSourceDataEXT`) depend on selector enums (`VkDescriptorType`, `VkDescriptorMappingSourceEXT`).

**Integration role**
- Acts as authoritative registry input for generated C headers, validation metadata, loader/ICD interfaces, and extension tables in Mesa/Vulkan toolchains.
- The transition to `API Constants` and core enums marks a boundary between type declarations and token namespace definitions consumed by generators.

**Risks**
- Alias churn (`EXT`/`KHR`/vendor aliases) can cause accidental duplicate handling or stale mappings in generators.
- `len`/pointer/count contracts are dense; mistakes here propagate to invalid validation layers or bindings.
- `noautovalidity` fields indicate areas where automatic validation is intentionally limited; higher chance of manual-spec mismatch.
- Heavy platform-specific handles increase portability and conditional-compilation complexity.
- New/experimental vendor blocks (data graph, tensor, descriptor heap mapping) may evolve quickly and break downstream assumptions.

**Study notes**
- Read this chunk by pattern, not linearly: feature bits -> properties -> create/dispatch/runtime structs.
- Track extension families by suffix (`KHR/EXT/NV/ARM/QCOM/...`) and alias relationships first.
- For tooling work, prioritize verifying:
  - `sType`/`values` consistency,
  - `structextends` chain legality,
  - `len` fields and optionality pairs,
  - selector-driven unions against enum domains.
