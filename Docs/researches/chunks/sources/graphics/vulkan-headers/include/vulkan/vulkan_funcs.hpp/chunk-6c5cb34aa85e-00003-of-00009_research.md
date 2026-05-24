### Chunk Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan_funcs.hpp` (chunk-6c5cb34aa85e-00003-of-00009)

**Purpose**
- This chunk is part of Vulkan-Hpp’s generated C++ wrapper implementations.
- It maps C++ member functions on `Device`, `Instance`, `PhysicalDevice`, `Queue`, and `CommandBuffer` to raw Vulkan C entry points (`vk*`), with optional “enhanced mode” overloads.

**Important symbols/configuration**
- `IS_DISPATCHED(...)`: compile-time gating for whether a command exists in the dispatch type.
- `VULKAN_HPP_DISPATCH_LOADER_DYNAMIC`: enables runtime function-pointer presence checks (`VULKAN_HPP_ASSERT(d.vk... )`).
- `VULKAN_HPP_DISABLE_ENHANCED_MODE`: disables reference/RAII/vector convenience overloads, leaving pointer-style wrappers.
- `VULKAN_HPP_NO_EXCEPTIONS`: switches some parameter checks from throwing `LogicError` to asserts.
- `VULKAN_HPP_NO_SMART_HANDLE`: disables `UniqueHandle` overloads.
- `VK_USE_PLATFORM_*`: platform-conditional surface APIs (`XLIB`, `XCB`, `WAYLAND`, `ANDROID`, `WIN32`).
- `VULKAN_HPP_HANDLE_ERROR_OUT_OF_DATE_AS_SUCCESS`: alters accepted result set for present/acquire paths.

**Dependencies**
- Relies on Vulkan C handles/types and function pointers in `Dispatch`.
- Heavy use of Vulkan-Hpp utility types: `ArrayProxy`, `StructureChain`, `Optional`, `ResultValueType`, `UniqueHandle`, `detail::resultCheck`, `detail::createResultValueType`.
- Uses `reinterpret_cast` between Vulkan-Hpp structs and C Vulkan structs consistently.

**Integration role**
- Core ABI bridge layer: this is where typed C++ API calls become actual `vk*` invocations.
- Implements extension/version feature surfaces for:
  - Vulkan 1.3/1.4-era commands (`synchronization2`, `dynamic_rendering`, `maintenance5/6`, host image copy, map/unmap2).
  - WSI stack (`VK_KHR_surface`, `swapchain`, `display`, platform surfaces).
  - Debug extensions (`VK_EXT_debug_report`, `VK_EXT_debug_marker`).
  - Video queue entry points (`VK_KHR_video_queue`).
- Provides both low-level pointer APIs and higher-level RAII/vector/result-check variants.

**Risks / edge cases**
- Runtime availability checks are mostly asserts; in non-assert builds, missing function pointers can become hard failures.
- `reinterpret_cast` assumes strict layout compatibility between Hpp/C structs.
- Two-call enumeration loops (`count -> resize -> fetch`, retry on `eIncomplete`) are correct pattern but still sensitive to changing driver state.
- Behavior differences with/without exceptions (assert vs throw) can change failure mode.
- Swapchain acquire/present result handling depends on macro policy for `eErrorOutOfDateKHR`.

**Study notes**
- Pattern to learn: each command often appears as:
  1. raw pointer overload,
  2. enhanced overload (references/ArrayProxy),
  3. optional RAII/`UniqueHandle` overload for creators.
- Grouping in this chunk is by extension/version blocks; tracing by `//=== VK_* ===` comments is the fastest way to navigate.
- Chunk ends mid-function (`beginVideoCodingKHR` enhanced overload), so related video wrappers continue in next chunk.
