## CHUNK Notes: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes 262144–524288)

### Purpose
This chunk is a large registry segment defining Vulkan `type` metadata (mostly `struct`, some `union`, many `alias` entries). It encodes ABI and validation semantics used by generators (headers, dispatch, validation rules, docs), not runtime logic.

### Important Symbols / Configuration Patterns
- Core schema fields repeated across entries:
  - `category`, `name`, `alias`, `structextends`, `returnedonly`, `allowduplicate`, `requiredlimittype`
  - member attributes: `optional`, `len`, `externsync`, `noautovalidity`, `values` (`sType` tags), `featurelink`, `selector/selection`, `limittype`
- Heavy pNext-chain ecosystem:
  - Feature/property carriers (`VkPhysicalDevice*Features*`, `VkPhysicalDevice*Properties*`)
  - Create/bind/query extension structs (`Vk*CreateInfo`, `Vk*Info`, `Vk*Properties`)
- Promotion/back-compat aliasing:
  - Many `KHR`/`EXT` names alias core structs (e.g., `VkPhysicalDeviceFeatures2KHR -> VkPhysicalDeviceFeatures2`)
- Notable domains in this chunk:
  - Presentation/swapchain timing (`VkPresentInfoKHR`, `VkPresentId*`, `VkPresentTiming*`, `VkSurfaceCapabilities2*`)
  - Debug APIs (`VkDebugReport*`, `VkDebugMarker*`, `VkDebugUtils*`)
  - External memory/semaphore/fence interop (Win32, FD, Zircon, Metal, Android, SciSync/SciBuf)
  - NV advanced features (device generated commands, cluster acceleration structures)
  - Descriptor indexing / inline uniform block / render pass v2 / timeline semaphore
  - Maintenance feature/property ladder (`maintenance4` … `maintenance11`)

### Dependencies
- Depends on Vulkan XML registry grammar and Vulkan type universe (enums/handles defined elsewhere in file).
- Platform ABI dependencies: `HANDLE`, `LPCWSTR`, `DWORD`, `zx_handle_t`, `AHardwareBuffer`, `CAMetalLayer`, `NvSci*`.
- Tooling dependency: Mesa/Vulkan codegen paths must interpret XML attributes consistently.

### Integration Role
- Serves as canonical source for generated C headers and extension capability plumbing.
- Drives feature negotiation and limits/property querying through `VkPhysicalDevice*` chains.
- Encodes synchronization and validity hints consumed by validation tooling (`externsync`, `noautovalidity`, `len`, selector unions).

### Risks / Fragility
- Alias/promotion drift can create duplicate or conflicting generated symbols.
- Platform-specific handle structs increase portability hazards in generators.
- Union selector correctness (`selector`/`selection`) is easy to mishandle in bindings.
- Bitfield structs flagged as non-normative in C layout (cluster structs) are high risk for language bindings.
- `allowduplicate` + `structextends` combinations can cause pNext chain ambiguity if tooling is naive.
- `vulkan` vs `vulkansc` split members (e.g., `oldSwapchain`) require API-profile-aware generation.

### Study Notes
- Trace how this repo consumes `vk.xml` attributes into generated code (especially `externsync`, `limittype`, alias collapsing).
- Verify handling of newest maintenance structs and present-timing structs in downstream generators.
- Cross-check extension promotion map (KHR/EXT/NV -> core) to prevent duplicate wrappers.
