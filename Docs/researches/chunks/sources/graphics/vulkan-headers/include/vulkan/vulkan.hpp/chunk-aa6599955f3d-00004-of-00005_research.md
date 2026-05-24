## CHUNK Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan.hpp` (bytes 786432–1048576)

### Purpose
This chunk is the Vulkan-Hpp dispatch/meta layer that:
- Declares many `StructExtends<ExtStruct, BaseStruct>` specializations to encode valid `pNext` chains at compile time.
- Implements `detail::DynamicLoader` (optional) to load the Vulkan shared library at runtime.
- Defines `detail::DispatchLoaderDynamic`, a large function-pointer table plus `init(...)` routines that resolve Vulkan core + extension entry points.

### Important symbols/configuration
- `StructExtends<..., ...> { value = true; }`
  - Compile-time trait listing which extension structs can legally extend which parent structs.
  - Includes many new extensions (`KHR/EXT/NV/QCOM/ARM/...`) and platform-specific entries.
- `#if defined(VK_USE_PLATFORM_...)` / `#if defined(VK_ENABLE_BETA_EXTENSIONS)`
  - Platform and beta gating for traits and function pointers.
- `detail::DynamicLoader`
  - Uses `LoadLibraryA`/`dlopen`, `GetProcAddress`/`dlsym`, RAII unload in destructor.
  - Apple path fallbacks (`libvulkan*.dylib`, `/usr/local/lib`, `/opt/homebrew`, MoltenVK/framework paths).
- `DispatchLoaderDynamic`
  - Stores hundreds of `PFN_vk...` members, initialized to `0`.
  - Uses `PFN_dummy ..._placeholder` when platform APIs are not compiled in.
  - `init()` overloads:
    - `init()` via static dynamic loader
    - `init(PFN_vkGetInstanceProcAddr)`
    - `init(VkInstance, gipa, VkDevice, gdpa)`
    - `init(Instance)` for bulk symbol resolution
  - Alias/fallback wiring pattern, e.g. if core symbol missing, assign KHR/EXT equivalent.

### Dependencies
- Vulkan C API typedefs (`PFN_vk*`, `VkInstance`, `VkDevice`) and macro config from Vulkan headers.
- OS loader APIs:
  - Windows: `LoadLibraryA`, `FreeLibrary`, `GetProcAddress`
  - Unix-like: `dlopen`, `dlclose`, `dlsym`
- Standard C++ runtime (`std::runtime_error`, move semantics, `std::swap`, `std::getenv`).

### Integration role
- Central bridge between Vulkan-Hpp C++ wrappers and raw Vulkan driver symbols.
- Enables runtime dispatch without link-time dependence on Vulkan loader when configured.
- Ensures extension/core compatibility handling in one place (especially KHR/EXT/core promotion overlap).

### Risks
- Function pointers can remain null if extension/version/platform support is absent; callers must guard usage.
- Macro mismatch (`VK_USE_PLATFORM_*`, beta flags) can hide required APIs at compile time.
- Large generated init surface is brittle for manual edits; regeneration drift is a maintenance hazard.
- Casting from `dlsym/GetProcAddress` is inherently low-level and platform-sensitive.
- Apple fallback search logic may still fail in unusual deployment layouts.

### Study notes
- Read this chunk as generated code with repeated pattern blocks, not handcrafted logic.
- Useful mental model:
  1. Compile-time legality: `StructExtends`
  2. Runtime library load: `DynamicLoader`
  3. Runtime symbol binding: `DispatchLoaderDynamic::init(...)`
- For debugging dispatch issues, inspect:
  - which `init(...)` overload was called,
  - whether `vkGetInstanceProcAddr` was valid,
  - whether symbol fallback (core vs KHR/EXT) executed.
