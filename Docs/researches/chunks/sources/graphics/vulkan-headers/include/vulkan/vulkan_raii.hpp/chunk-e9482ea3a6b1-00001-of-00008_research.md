## `sources/graphics/vulkan-headers/include/vulkan/vulkan_raii.hpp` (chunk `0-262144`)

### Purpose
- Generated C++ RAII layer over Vulkan C API (`vulkan.hpp` ecosystem), focused here on bootstrapping dispatch and early handle wrappers.
- Builds per-scope dispatch tables (`Context`, `Instance`, `Device`) and exposes safer C++ ownership/lifetime patterns for Vulkan handles.

### Important symbols and configuration
- `detail::ContextDispatcher`, `detail::InstanceDispatcher`, `detail::DeviceDispatcher`: load and store `PFN_vk*` function pointers via `vkGetInstanceProcAddr` / `vkGetDeviceProcAddr`.
- Macro gates:
  - `VULKAN_HPP_DISABLE_ENHANCED_MODE`: disables this RAII header content.
  - `VULKAN_HPP_ENABLE_DYNAMIC_LOADER_TOOL`: `Context` can self-load `vkGetInstanceProcAddr`.
  - Many `VK_USE_PLATFORM_*` and `VK_ENABLE_BETA_EXTENSIONS` switches to include/exclude platform/extension entrypoints.
- Alias/fallback pattern: extension/core symbol bridging, e.g. assign `KHR`/`EXT` function pointer when core pointer is missing.
- `PFN_dummy` placeholders keep layout/compilation stable when platform macros are off.
- RAII types introduced:
  - Forward declarations for many handles (`Instance`, `Device`, `SurfaceKHR`, `SwapchainKHR`, etc.).
  - Implemented in this chunk: `Context` and start of `Instance` wrapper with move-only ownership and `clear()/release()`.

### Dependencies
- C++ STL: `<memory>` (`std::unique_ptr`), `<utility>` (`std::move`, `std::swap`, `exchange`).
- Vulkan-Hpp base: `<vulkan/vulkan.hpp>`, `DispatchLoaderBase`, `DynamicLoader`, result wrappers (`ResultValueType`), `Optional`, Vulkan typedefs/handles.
- Runtime dependency on Vulkan loader/ICD providing valid proc addresses.

### Integration role
- Core plumbing layer that higher RAII handle classes rely on for all command dispatch.
- `Context` creates instances and enumerates instance-level capabilities.
- `Instance` owns `VkInstance`, constructs `InstanceDispatcher`, and becomes the bridge to physical devices, surfaces, and extension-specific instance commands.
- Device-level dispatcher in this chunk preloads a very large function surface (core + extensions), enabling unified call sites later in the file.

### Risks and caveats
- Function pointer validity is runtime-dependent; missing extension enablement/loader support can leave pointers null.
- Platform macro mismatch (`VK_USE_PLATFORM_*`) can hide required entrypoints at compile time.
- Extremely large generated surface increases maintenance/debug complexity; behavior tracks XML registry generation, not hand-written intent.
- Header-version coupling: dispatchers assert `VK_HEADER_VERSION` match.
- Fallback aliasing can mask which exact API path (core vs extension) is active during debugging.

### Study notes
- Read top-down as a pipeline: `ContextDispatcher` → `InstanceDispatcher` → `DeviceDispatcher` → RAII handle wrappers.
- Track ownership semantics in wrappers (`clear`, `release`, move-only) to avoid double-destroy or leaked raw handles.
- When debugging call failures, verify three layers: enabled extension, loaded function pointer, and correct platform macro branch.
- This chunk is partial; it ends mid-`Instance` method declarations, so full behavior for many wrappers is in later chunks.
