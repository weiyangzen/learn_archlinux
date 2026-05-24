## `sources/graphics/vulkan-headers/include/vulkan/vulkan_funcs.hpp` (chunk `6c5cb34aa85e-00004-of-00009`)

### Purpose
This chunk is generated C++ wrapper glue for many Vulkan extension/core-promoted commands. It maps typed C++ handles/structs (`CommandBuffer`, `Device`, `Instance`, `PhysicalDevice`) to raw `vk*` calls, with optional enhanced ergonomics (RAII, vectors, `StructureChain`, exceptions).

### Important symbols and configuration
- `IS_DISPATCHED(vk...)` in template `enable_if`: compile-time inclusion only when command is available in the dispatch table.
- `VULKAN_HPP_ASSERT(d.getVkHeaderVersion() == VK_HEADER_VERSION)`: runtime/header compatibility guard.
- `VULKAN_HPP_DISPATCH_LOADER_DYNAMIC == 1`: extra null-function-pointer asserts for extension availability.
- `VULKAN_HPP_DISABLE_ENHANCED_MODE`: toggles raw pointer-style wrappers vs richer overloads.
- `VULKAN_HPP_NO_EXCEPTIONS`: switches from throwing `LogicError`/`resultCheck` behavior to assert-only paths.
- `VULKAN_HPP_NO_SMART_HANDLE`: gates `UniqueHandle<>` convenience factories.
- `VULKAN_HPP_HANDLE_ERROR_OUT_OF_DATE_AS_SUCCESS`: alters accepted result sets for some swapchain/display timing calls.
- Platform gates: `VK_USE_PLATFORM_GGP`, `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_VI_NN`, `VK_USE_PLATFORM_XLIB_XRANDR_EXT`.

### Dependencies
- Core Vulkan C API symbols and extension entry points (KHR/EXT/NV/NVX/AMD/GOOGLE/NN/GGP families).
- VULKAN_HPP utility types/helpers: `ArrayProxy`, `Optional`, `StructureChain`, `ResultValueType`, `UniqueHandle`, `detail::resultCheck`, `detail::createResultValueType`.
- Heavy use of `reinterpret_cast` between C++ wrapper types and `Vk*` ABI structs/handles.

### Integration role
- Acts as the high-volume dispatch layer used by higher-level Vulkan-Hpp consumers.
- Standardizes repetitive Vulkan calling patterns:
  - command recording wrappers (`CommandBuffer::*`)
  - object creation/destruction wrappers (`Device::*`, `Instance::*`)
  - property/query enumeration wrappers (`PhysicalDevice::*`) with two-call + resize + `eIncomplete` retry loops
  - extension-to-core promotion messaging in assert strings (e.g., “or `VK_VERSION_1_1/1_2/1_3/1_4`”).

### Risks and edge cases
- Safety relies partly on assertions; in release builds, null dispatch function pointers may not be guarded unless caller validated extensions.
- `reinterpret_cast` assumes strict layout compatibility of Vulkan-Hpp structs with `Vk*` structs.
- Size-coupled inputs (`ArrayProxy` pairs like buffers/offsets/metadata) can throw or assert on mismatch.
- Resource ownership correctness depends on choosing matching create/destroy variants and allocator propagation.
- Platform-specific handle APIs (`HANDLE`, `fd`, Xlib display objects) bring OS-lifetime and portability hazards.
- `StructureChain` paths manually shuttle `pNext`; incorrect chain composition by caller can silently drop extension data.
- Chunk ends mid-function (`getDisplayModeProperties2KHR` structure-chain overload), so this view is incomplete.

### Study notes
- Read wrappers in pairs: raw C-style overload then enhanced overload(s); behavior differences are macro-driven.
- For query/enumeration APIs, note the canonical retry idiom on `Result::eIncomplete`.
- For promoted extensions, check assert strings to understand fallback core version expectations.
- Good anchor families in this chunk: video (`VK_KHR_video_*`), dynamic rendering, external memory/semaphore/fence (Win32/fd), display/display timing, renderpass2, performance query.
