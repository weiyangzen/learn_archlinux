## CHUNK: `sources/graphics/vulkan-headers/registry/vk.xml` (bytes `786432-1048576`)

### Purpose
This chunk defines a large block of Vulkan registry type metadata, mainly `struct`/`union` declarations for newer core and extension features. It is schema input for header/code generation and validation rule generation, not runtime logic.

### Important symbols and configuration patterns
- Heavy use of feature/property query structs:
  - `VkPhysicalDevice*Features*`, `VkPhysicalDevice*Properties*`, `Vk*Capabilities*`.
- Major domains present in this chunk:
  - Device generated commands (`VkGeneratedCommands*EXT`, `VkIndirectExecutionSet*EXT`, token unions/selectors).
  - Synchronization2 and submit2 (`VkMemoryBarrier2`, `VkDependencyInfo`, `VkSubmitInfo2` + `KHR` aliases).
  - Host image copy (`VkCopyMemoryToImageInfo`, `VkHostImageLayoutTransitionInfo`, related `EXT` aliases).
  - Vulkan Video decode/encode families (H264/H265/VP9/AV1 profile/capability/session/DPB/rate control structs).
  - Descriptor buffer (`VkPhysicalDeviceDescriptorBuffer*EXT`, `VkDescriptorDataEXT`, capture/replay descriptor structs).
  - Dynamic rendering (`VkPipelineRenderingCreateInfo`, `VkRenderingInfo`, inheritance/rendering attachment structs).
  - Pipeline library/binary and shader module identifier features.
  - Micromap and ray-tracing motion/displacement micromap structs.
  - Platform/vendor-specific blocks (FUCHSIA buffer collections, DRM, CUDA/NVX/NV, ARM/AMD/VALVE/KHR/EXT variants).
- Registry schema mechanics used throughout:
  - `structextends`, `returnedonly`, `requiredlimittype`, `alias`.
  - pointer/count contracts via `len=...`.
  - discriminated unions via `selector`/`selection`.
  - validation hints via `optional`, `noautovalidity`, `limittype`.
  - API-conditioned fields (`api="vulkan,vulkanbase"` vs `api="vulkansc"`).

### Dependencies
- Depends on many previously-declared Vulkan base handles/enums/flags (`VkStructureType`, `VkFormat`, `VkImageLayout`, etc.).
- Explicit includes/requires for video codec standard headers:
  - `vk_video/vulkan_video_codec_{h264,h265,vp9,av1}std*.h`.
- Platform-specific external types appear (e.g., `zx_handle_t` for FUCHSIA), implying conditional generation/guards in downstream headers.

### Integration role
This chunk is a central compatibility map linking:
- core/KHR/EXT/NV aliases,
- feature enable structs in `pNext` chains,
- capability/property query outputs,
- command/data model structs used by generated Vulkan headers, loaders, bindings, and validation layers.

### Risks
- High parser complexity: unions/selectors, `len` expressions, aliases, and conditional API fields must all be handled correctly.
- Pointer-count mismatches are easy for consumers (`p*` + `*Count` patterns).
- Many near-duplicate vendor/core variants can cause accidental type confusion.
- Some structs note non-portable C layout concerns (bitfields in motion instance structs); consumers must follow spec-defined layout rules, not compiler assumptions.
- Platform-specific blocks can break builds if guards/tooling are incomplete.

### Study notes
- Study by domain, not linearly: sync2, dynamic rendering, descriptor buffer, video, micromap.
- Track alias pairs (`KHR`/`EXT`/core) to understand promotion paths.
- Focus on `structextends` relationships: they define legal `pNext` chaining and are key to correct feature negotiation.
- For video/micromap/descriptor-buffer, map capability structs to corresponding create/info structs to see full enablement flow.
