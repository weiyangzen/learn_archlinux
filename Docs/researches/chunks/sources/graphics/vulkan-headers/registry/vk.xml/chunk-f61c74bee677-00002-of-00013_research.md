## `sources/graphics/vulkan-headers/registry/vk.xml` (chunk `f61c74bee677-00002-of-00013`)

### Purpose
This chunk is a dense schema segment defining Vulkan `type` entries (mostly `struct`, plus some `union`/aliases) used for:
- `pNext` feature/property chains
- swapchain/presentation control
- external memory/semaphore/fence interop across platforms
- debug/validation metadata
- modern core feature blocks (descriptor indexing, timeline semaphores, renderpass2, maintenance*, etc.)
- many vendor/extension-specific capabilities (NV/EXT/KHR/AMD/ANDROID/FUCHSIA/HUAWEI/GOOGLE/MVK)

### Important Symbols / Configuration Patterns
- Common schema attributes: `structextends`, `returnedonly`, `requiredlimittype`, `allowduplicate`, `alias`, `optional`, `len`, `externsync`, `noautovalidity`, `featurelink`, `selector`/`selection`.
- Key base-chain types appear repeatedly:
  - `VkPhysicalDeviceFeatures2`, `VkPhysicalDeviceProperties2`, `Vk*Info2` query/creation structs.
  - `VkPresentInfoKHR` extension structs (`VkPresentIdKHR`, `VkPresentTimingsInfoEXT`, etc.).
- Promotion/compatibility aliases are pervasive (`*KHR` / `*EXT` aliases to core names), critical for loader/header compatibility.
- Union dispatch pattern: `VkClusterAccelerationStructureOpInputNV` selected by `opType`.
- Explicit limits metadata via `limittype` (`max`, `min`, `exact`, `bitmask`, etc.) indicates how generated docs/validation classify fields.

### Dependencies
- Depends on core Vulkan handle/enums (`VkStructureType`, `VkBool32`, `VkDeviceAddress`, `VkFormat`, etc.) and prior type declarations.
- Pulls in OS/vendor native types:
  - Win32 (`HANDLE`, `LPCWSTR`, `SECURITY_ATTRIBUTES`, `DWORD`)
  - Fuchsia (`zx_handle_t`)
  - Android (`AHardwareBuffer`)
  - Apple/Metal (`CAMetalLayer`)
  - NVIDIA Sci (`NvSciBuf*`, `NvSciSync*`)
- Strong coupling to extension namespaces (KHR/EXT/NV/AMD/QCOM/HUAWEI/GOOGLE/MVK/ANDROID), with cross-links through `structextends`.

### Integration Role
This section feeds Vulkan header/codegen pipelines:
- C struct layouts and alias maps
- valid usage generation (count-pointer relationships, optionality, sync annotations)
- feature/property query chains and extension negotiation paths
- API portability surface across platforms and promoted extensions

### Risks / Sharp Edges
- Alias/promoted-name confusion can cause duplicate handling bugs in generators.
- `pNext` chain misuse risk is high (wrong `sType`, wrong `structextends` context).
- `noautovalidity`/manual validation fields imply tooling must not assume automatic checks.
- Bitfield structs marked non-normative in C layout (cluster structs) are portability-sensitive.
- Platform-specific handle structs can compile-break if guards/types are missing.
- Counted arrays (`len=...`) and `optional=true` combinations are easy sources of invalid state.

### Study Notes
- Study by feature families, not linearly: presentation, external sync/memory, descriptor indexing, renderpass2, timeline semaphores.
- Track three things per struct: `sType` constant, allowed `structextends` parents, and whether it is input vs `returnedonly`.
- Build a quick map of “core type + KHR/EXT alias” pairs; this chunk contains many promotion-era duplicates.
- For validation/tooling work, prioritize fields with `len`, `externsync`, `selector`, and `noautovalidity`.
