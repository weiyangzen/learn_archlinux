### `sources/graphics/vulkan-headers/include/vulkan/vulkan_handles.hpp` (chunk `6ce0ba9215de-00007-of-00007`)

**Purpose**
- This chunk is the late portion of Vulkan-Hpp handle declarations, finishing `PhysicalDevice` wrappers and introducing a large part of `Instance` wrappers.
- It exposes C++ template declarations that mirror Vulkan C API commands for querying capabilities, creating/destroying surfaces/debug objects, and instance/global enumeration.

**Important symbols / configuration**
- Dispatch gating: `IS_DISPATCHED(vk...)` + `Dispatch = VULKAN_HPP_DEFAULT_DISPATCHER_TYPE` on almost every wrapper.
- Mode split:
  - Raw mode (`VULKAN_HPP_DISABLE_ENHANCED_MODE`): C-style pointer/count APIs returning `Result` or `void`.
  - Enhanced mode: `ResultValueType<T>`, `std::vector`, `StructureChain`, `Optional<>`, string overloads, and convenience return types.
- Ownership helpers:
  - `UniqueHandle<..., Dispatch>` overloads behind `#ifndef VULKAN_HPP_NO_SMART_HANDLE`.
  - Handle traits: `CppType<>`, `isVulkanHandleType<>`, and conversions/operators for `PhysicalDevice`/`Instance`.
- Platform/extension guards:
  - Extensive `VK_USE_PLATFORM_*` blocks (Win32/Xlib/Xcb/Wayland/Android/iOS/macOS/Metal/Fuchsia/QNX/DirectFB/OHOS/UBM/etc.).
  - Extension-scoped APIs (KHR/EXT/NV/ARM/SEC), including newer ARM data-graph and cooperative-matrix/vector families.

**Dependencies**
- Strong dependence on Vulkan-Hpp core meta/types/macros:
  - `ResultValueType`, `StructureChain`, `Optional`, `UniqueHandle`, allocator typing via `std::enable_if<std::is_same<...>>`.
- Depends on platform-native types (`IDirectFB`, `_screen_window`, `ubm_device`, etc.) when corresponding platform macros are enabled.
- Uses Vulkan C handles/types (`VkInstance`, `VkPhysicalDevice`, `SurfaceKHR`, callback structs, extension structs).

**Integration role**
- This is a central API surface layer: app/framework code calls these wrappers instead of raw `vk*` symbols.
- Bridges instance lifecycle and discovery flows:
  - global: `createInstance`, enumerate layers/extensions/version.
  - instance: enumerate physical devices/groups, create/destroy surfaces, debug callbacks/messengers.
- Keeps API parity while offering optional C++ ergonomics without changing underlying Vulkan semantics.

**Risks / gotchas**
- Compile-time API shape varies heavily by macros (`VULKAN_HPP_DISABLE_ENHANCED_MODE`, platform defines, smart-handle toggle), so ABI/source expectations must match build config.
- Many overloaded templates can cause ambiguous calls or verbose diagnostics if argument types are slightly off.
- `UniqueHandle` availability is conditional; code using `...Unique` helpers must guard for `VULKAN_HPP_NO_SMART_HANDLE`.
- Platform-specific declarations require proper platform headers/types to be visible, or builds may fail in mixed-target setups.

**Study notes**
- Read this chunk as a declaration matrix: same Vulkan command exposed in raw/enhanced/unique variants.
- For learning, trace one command family end-to-end (e.g., `createWin32SurfaceKHR` or `getSurfaceFormats2KHR`) across:
  1. raw pointer-count form,
  2. enhanced vector/value form,
  3. unique-handle form (if applicable).
- Note the transition point in this chunk: end of `PhysicalDevice` class and start of `Instance` class plus free/global wrappers and generic handle comparison operators.
