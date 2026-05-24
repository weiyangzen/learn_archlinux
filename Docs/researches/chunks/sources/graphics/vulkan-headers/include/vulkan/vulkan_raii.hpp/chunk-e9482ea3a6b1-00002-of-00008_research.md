## `sources/graphics/vulkan-headers/include/vulkan/vulkan_raii.hpp` (chunk `00002/00008`)

**Purpose**
- This chunk defines a large middle block of the Vulkan-Hpp RAII layer: `PhysicalDevice`, `Device`, and multiple resource wrappers (`AccelerationStructureKHR/NV`, `Buffer`, `BufferView`, `CommandPool`, `CommandBuffer`, plus platform-specific `BufferCollectionFUCHSIA`).
- It maps C Vulkan commands to C++ member functions, grouped by core versions (`VK_VERSION_1_0` … `1_4`) and extension namespaces (`VK_KHR_*`, `VK_EXT_*`, `VK_NV_*`, `VK_ARM_*`, etc.).

**Important symbols / configuration**
- RAII handle wrappers store raw Vulkan handle + dispatcher + optional allocator pointer.
- Ownership model is encoded by special member functions:
  - Move-only owning types (`Device`, `Buffer`, `CommandPool`, etc.) destroy handles in `clear()`/destructor.
  - `PhysicalDevice` is copyable and non-owning (clears to null; no destroy call).
- Core utility patterns repeated across classes:
  - `release()` detaches ownership.
  - `getDispatcher()` asserts header version match (`VK_HEADER_VERSION`).
  - `operator*` and implicit conversion expose raw Vulkan handle types.
- Compile-time gates heavily control API surface:
  - `VK_USE_PLATFORM_*` for platform APIs (Win32, Xlib/Xcb/Wayland, Fuchsia, Metal, OHOS, QNX, DirectFB, etc.).
  - `VK_ENABLE_BETA_EXTENSIONS` for provisional APIs.
  - `VULKAN_HPP_NO_EXCEPTIONS` toggles convenience constructors.
- Return/error model uses `ResultValueType<T>` and `ResultValue<>` wrappers, with `VULKAN_HPP_NOEXCEPT(_WHEN_NO_EXCEPTIONS)` annotations.

**Dependencies**
- Internal Vulkan-Hpp abstractions: `detail::InstanceDispatcher`, `detail::DeviceDispatcher`, `ArrayProxy`, `StructureChain`, `Optional`, `ResultValueType`.
- Vulkan C API function pointers loaded through dispatcher (`vkDestroyDevice`, `vkCreateBuffer`, `vkCmd*`, etc.).
- STL usage: `std::vector`, `std::pair`, `std::array`, `std::unique_ptr`, `std::swap`, `std::exchange`, `std::string`.

**Integration role**
- This is the main typed façade that higher-level C++ Vulkan code uses instead of direct `vk*` calls.
- It centralizes extension discovery/use into compile-time-visible member methods while dispatching at runtime via proc addresses.
- `CommandBuffer` section is especially integration-critical: wraps a broad command recording surface (copy/dispatch/draw/rendering/barriers, plus many extension command variants).

**Risks / gotchas**
- Allocator lifetime risk: wrappers store `AllocationCallbacks const*`; caller must keep allocator alive as long as object may destroy.
- Duplication between core and KHR/EXT aliases (e.g., `get*` and `get*KHR/EXT`) can cause API confusion and accidental mixed usage.
- Platform/extension-conditioned methods can silently disappear between builds depending on defines.
- Large generated surface area increases maintenance/testing burden; behavior correctness depends on dispatcher initialization and enabled extensions.

**Study notes**
- Read this chunk as generated “command family catalogs” per class rather than handcrafted logic.
- For understanding ownership semantics, focus on `clear()`, destructor, copy/move ops per wrapper type.
- For call-site behavior, map member names directly to underlying `vk*` command names in comments.
- Track versioned evolution: many APIs appear as core + extension variants; prefer core when targeting newer Vulkan baselines.
