## CHUNK: `sources/graphics/vulkan-headers/include/vulkan/vulkan_raii.hpp` (bytes 1048576–1310720)

### Purpose
This chunk implements RAII-style C++ wrapper methods for a large set of Vulkan core (`VK_VERSION_1_3`, `1_4`) and extension APIs. It translates typed C++ calls into raw `vk*` dispatcher calls, performs lightweight validation, and normalizes result handling.

### Important symbols and configuration
- `getDispatcher()->vk...`: central dynamic dispatch to Vulkan function pointers.
- `VULKAN_HPP_ASSERT(...)`: runtime guard that required function pointer/feature is present.
- `detail::resultCheck(...)`: validates `VkResult` and throws/asserts based on build mode.
- `detail::createResultValueType(...)`: wraps return values into `ResultValueType<T>` conventions.
- `StructureChain<...>` overloads: supports `pNext` extensibility patterns for query outputs.
- `ArrayProxy<T>` inputs: span-like argument passing with size checks.
- `Optional<AllocationCallbacks const>`: allocator threading for handle-creation wrappers.
- Build/config macros affecting behavior:
  - `VULKAN_HPP_NO_EXCEPTIONS` (assert-only path vs `LogicError` throws).
  - `VULKAN_HPP_HANDLE_ERROR_OUT_OF_DATE_AS_SUCCESS` (swapchain/out-of-date semantics).
  - Platform gates like `VK_USE_PLATFORM_XLIB_KHR`, `..._XCB_...`, `..._WAYLAND_...`, `..._WIN32_...`, etc.

### Dependencies
- Vulkan-Hpp RAII infrastructure (`Device`, `CommandBuffer`, `SwapchainKHR`, `PhysicalDevice`, `Instance`, etc.).
- Vulkan C structs/enums/handles via `reinterpret_cast`/`static_cast`.
- STL types (`std::vector`, `std::pair`, `std::string`).
- Platform-native types in conditional blocks (`Display`, `xcb_connection_t`, `wl_display`, `HANDLE`, file descriptors).

### Integration role
- Serves as the high-volume binding layer between RAII objects and Vulkan driver entrypoints.
- Covers major domains in this span:
  - Core sync/copy/rendering/dynamic state (`*_2`, dynamic rendering, maintenance4/5/6 helpers).
  - Surface/swapchain and presentation queries/operations.
  - Display/display-plane/display-mode paths.
  - External memory/semaphore/fence (fd/win32 handles).
  - Video queue/decode/session management.
  - Debug/report/marker/utils utilities.
- Preserves Vulkan’s two-call enumeration idiom (`count -> allocate -> fetch`, retry on `eIncomplete`).

### Risks and caveats
- Correctness depends on caller enabling matching extensions/features; assertions may be compiled out in some builds.
- Heavy use of `reinterpret_cast` assumes strict ABI/layout compatibility between Hpp and C structs.
- Enumeration loops can still race with changing driver state; code mitigates with `eIncomplete` retry.
- Behavior differences between exception and no-exception builds can hide misuse in release configurations.
- Macro-controlled acceptance of `eErrorOutOfDateKHR` changes control flow expectations for swapchain logic.
- Platform-gated sections may silently be unavailable depending on compile flags/headers.

### Study notes
- Learn this file by pattern, not per-function memorization: most wrappers follow identical guard -> call -> result-check -> return flow.
- Track API evolution pairs: core vs `KHR` aliases (`beginRendering` vs `beginRenderingKHR`, renderpass2 core/KHR, etc.).
- Focus on a few reusable motifs:
  - result-return wrappers,
  - vector enumeration wrappers,
  - `StructureChain` query wrappers,
  - creation wrappers that return owning RAII handles.
