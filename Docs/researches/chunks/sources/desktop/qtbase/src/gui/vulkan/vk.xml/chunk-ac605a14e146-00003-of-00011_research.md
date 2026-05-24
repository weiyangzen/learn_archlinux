## Chunk Notes: `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (bytes 524288–786432)

### Purpose
This chunk is a dense registry segment defining Vulkan XML `type` entries (mostly `struct`/`union`) for modern core versions and many vendor/KHR/EXT/NV extensions. It encodes API schema used for generated headers, loader/validation metadata, and feature/property discovery via `pNext` chains.

### Important Symbols / Configuration Patterns
- **Ray tracing & acceleration structures**
  - `VkRayTracingPipelineCreateInfoKHR/NV`, shader group structs, SBT-related structs.
  - Geometry/build/copy/address structs (`VkAccelerationStructure*KHR/NV`) including host-or-device address unions.
- **Feature/property negotiation blocks**
  - Repeated `VkPhysicalDevice*Features*` and `VkPhysicalDevice*Properties*` structs for extension gating.
  - Large core rollups: `VkPhysicalDeviceVulkan11Features/Properties`, `Vulkan12`, `Vulkan13`, `Vulkan14`.
- **Synchronization2 model**
  - `VkMemoryBarrier2`, `VkImageMemoryBarrier2`, `VkBufferMemoryBarrier2`, `VkDependencyInfo`, `VkSubmitInfo2`.
- **Dynamic state expansion**
  - `VkPhysicalDeviceExtendedDynamicState{,2,3}FeaturesEXT` and related state payload structs.
- **Copy API modernization / host copy**
  - `Vk*Copy2` family and `VkCopy*Info2` objects plus host-image-copy structs.
- **Alias strategy**
  - Many `alias="..."` entries unify KHR/EXT/NV names onto canonical structs.

### Dependencies
- Strongly depends on previously declared Vulkan primitives/enums/handles (`VkStructureType`, `VkBool32`, `VkDeviceAddress`, flag enums, handles).
- Uses XML metadata contracts:
  - `structextends`, `returnedonly`, `optional`, `len`, `selector`, `selection`, `limittype`, `noautovalidity`.
- Cross-extension coupling through shared structs and aliases (core promotion of extension types).

### Integration Role
- Acts as authoritative schema for tooling/codegen rather than runtime logic.
- Drives:
  - C/C++ type generation,
  - validation rule derivation (array lengths, optionality, selector unions),
  - feature/property query plumbing in engine/framework integrations (including Qt Vulkan layers).

### Risks / Sharp Edges
- **Alias drift/confusion**: canonical vs alias names can cause duplicate handling bugs.
- **`pNext` complexity**: incorrect chain composition breaks feature enablement silently.
- **Union/selector correctness**: wrong `type`/selector pairing can produce invalid ABI usage.
- **Optional+len fields**: null/count mismatches are easy validation failures.
- **Bitfield layout warning**: acceleration instance bitfields note non-normative C layout; binary packing must follow spec, not compiler assumptions.

### Study Notes
- Read this chunk by domains: ray tracing, sync2, dynamic state, host copy, Vulkan 1.1–1.4 rollups.
- Track promotion paths: EXT/KHR/NV -> core (`alias` + duplicated feature names).
- For implementation work, build a checklist:
  1. feature struct enabled,
  2. property queried,
  3. required limits respected,
  4. correct `sType` + `pNext` chain,
  5. count/pointer consistency for all `len` fields.
