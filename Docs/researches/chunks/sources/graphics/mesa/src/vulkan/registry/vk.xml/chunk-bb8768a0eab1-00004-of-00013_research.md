## `sources/graphics/mesa/src/vulkan/registry/vk.xml` (CHUNK `chunk-bb8768a0eab1-00004-of-00013`)

### Purpose
This chunk is a dense schema block defining Vulkan API data types (mostly `struct`/`union`) for newer core and extension features. It drives generated headers/validation metadata rather than runtime logic.

### Important symbols and configuration patterns
- XML metadata patterns are central:
  - `structextends` defines legal `pNext` chain attachment points.
  - `returnedonly` and `requiredlimittype` mark query-only capability/property structs.
  - `alias` maps KHR/EXT/NV aliases onto canonical types.
  - `optional`, `len`, `selector`/`selection`, `noautovalidity`, `limittype` encode validation and ABI rules.
- Major feature groups in this chunk:
  - Device-generated commands (`VkGeneratedCommands*EXT`, `VkIndirectExecutionSet*EXT`, token layouts/unions).
  - Synchronization2 (`VkMemoryBarrier2`, `VkImageMemoryBarrier2`, `VkBufferMemoryBarrier2`, `VkDependencyInfo`, `VkSubmitInfo2` + KHR aliases).
  - Host image copy and dynamic rendering (`VkCopyMemoryToImageInfo`, `VkRenderingInfo`, `VkPipelineRenderingCreateInfo`, inheritance/rendering attachments).
  - Vulkan Video decode/encode model: base session/profile/capability structs and codec-specific H.264/H.265/VP9/AV1 structs; includes to `vk_video/*std*.h`.
  - Descriptor buffer and descriptor capture-replay (`VkPhysicalDeviceDescriptorBuffer*EXT`, `VkDescriptorDataEXT`, `VkDescriptorGetInfoEXT`, opaque capture info).
  - Ray tracing/micromap/motion/displacement structures (`VkAccelerationStructure*Motion*`, `VkMicromap*`, opacity/displacement micromap feature/property structs).
  - Vendor/platform-specific blocks (FUCHSIA buffer collections, NV CUDA interop, DRM properties, ARM/VALVE feature structs).

### Dependencies
- Strong type coupling to previously declared Vulkan handles/enums/bitmasks (`VkFormat`, `VkDeviceAddress`, `VkVideo*`, `VkMicromap*`, etc.).
- External codec header dependencies via `<type category="include">` and `requires=...` for `StdVideo*` types.
- Extensive extension-to-core compatibility through aliases (e.g., `...KHR` aliases to core structs).

### Integration role
- Acts as authoritative registry input for:
  - Vulkan headers/API signatures.
  - Loader/layer validation rule generation.
  - Capability/property query surfaces (`vkGetPhysicalDevice*2`, video capability queries, etc.).
- Enables cross-extension interoperability via consistent `pNext` extensibility and aliasing.

### Risks
- High schema fragility: wrong `len`/`selector`/`optional` annotations can create generator or validation defects.
- Alias drift risk: mismatches between canonical and alias structs can cause extension/core inconsistency.
- `noautovalidity` fields require manual validation in tooling; easy to under-validate.
- Very large, mixed vendor/core surface increases regression risk when rebasing registry versions.

### Study notes
- Read by thematic slices, not linearly: Sync2, Dynamic Rendering, Video, Descriptor Buffer, Ray Tracing/Micromaps.
- Track `structextends` chains to understand where each feature plugs into existing create/query structs.
- For video blocks, map base (`VkVideoProfileInfoKHR`, `VkVideoCapabilitiesKHR`) first, then codec-specific add-ons.
- Pay extra attention to unions (`VkIndirectExecutionSetInfoEXT`, `VkDescriptorDataEXT`, motion-instance unions) and their discriminator fields.
