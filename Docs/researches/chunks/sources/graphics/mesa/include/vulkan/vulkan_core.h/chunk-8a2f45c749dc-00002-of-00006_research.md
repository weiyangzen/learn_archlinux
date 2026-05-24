### `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `8a2f45c749dc-00002-of-00006`)

**Purpose**
- Declares a large mid-section of Vulkan C ABI: function-pointer typedefs (`PFN_vk*`), optional exported prototypes (`#ifndef VK_NO_PROTOTYPES`), version gates (`VK_VERSION_1_1` to `VK_VERSION_1_4`), and KHR WSI extension types/prototypes (`surface`, `swapchain`, `display`).

**Important symbols/configuration**
- Loader dispatch surface:
  - `PFN_vkGetInstanceProcAddr`, `PFN_vkGetDeviceProcAddr`, then extensive `PFN_vk*` sets for core/extended commands.
- Prototype gating:
  - `#ifndef VK_NO_PROTOTYPES` and `#ifndef VK_ONLY_EXPORTED_PROTOTYPES` control whether callable symbols are declared vs dynamic loading only.
- Version macros:
  - `VK_API_VERSION_1_1/1_2/1_3/1_4` plus many per-version structs/features/properties.
- Feature/property query model:
  - `VkPhysicalDevice*Features`, `VkPhysicalDevice*Properties`, `Vk*Info` structs with `sType`/`pNext` chaining.
- Sync and modern API upgrades:
  - 1.2 timeline semaphores, buffer device address; 1.3 `Vk*2` sync/copy (`VkDependencyInfo`, `VkSubmitInfo2`); 1.4 host image copy, map/unmap v2, pipeline robustness/global priority.
- WSI integration:
  - `VkSurfaceKHR`, `VkSwapchainKHR`, `VkDisplayKHR` handles and related create/query/present structs and functions.
- Large alias surface:
  - Many `KHR`/`EXT`/legacy alias constants map to same values.

**Dependencies**
- Relies on previously defined Vulkan base types/macros (`VkDevice`, `VkImage`, `VkStructureType`, `VKAPI_ATTR`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, etc.).
- Depends on compile-time extension toggles like `VK_ENABLE_BETA_EXTENSIONS`.
- Consumers depend on Vulkan loader behavior and correct per-instance/per-device function resolution.

**Integration role**
- Central contract header for Mesa’s Vulkan-facing compilation units and any user-space code including this tree.
- Provides ABI-stable declarations for:
  - Static link path (prototypes enabled).
  - Dynamic dispatch path (PFN types + `vkGet*ProcAddr`).
- Bridges core API evolution and extension namespaces into a single include surface used by drivers, layers, and apps.

**Risks**
- Alias/namespace confusion (`KHR`/`EXT`/legacy names) can cause duplicate handling bugs in wrappers/bindings.
- Mixing old/new synchronization and render-pass paths (`vkCmdPipelineBarrier` vs `vkCmdPipelineBarrier2`, render pass vs dynamic rendering) can create subtle correctness issues.
- 64-bit flag types (`VkFlags64`, `*Flags2`) require careful binding/FFI handling.
- `pNext` chain misuse (`sType` mismatch, wrong struct ordering) is a major runtime failure source.
- Conditional prototype visibility may break builds if project assumptions about `VK_NO_PROTOTYPES` differ.

**Study notes**
- Read this chunk in layers:
  1. Core 1.0 command ABI/prototype pattern.
  2. Per-version blocks (1.1 → 1.4) and what moved from extensions into core.
  3. WSI (`surface/swapchain/display`) object lifecycle and present flow.
- Build a quick map of “feature struct ↔ enabling commands” (e.g., timeline semaphore features/properties and wait/signal APIs).
- Track “old vs v2” command pairs to avoid accidental mixed usage in engine code paths.
