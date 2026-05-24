### `sources/graphics/vulkan-headers/include/vulkan/vulkan_handles.hpp` (chunk `00005/00007`)

**Purpose**
- This chunk is a large declaration block of `vk::Device` wrapper methods for many Vulkan extensions.
- It mirrors C Vulkan commands (`vk*`) into C++ API shapes (raw, enhanced, RAII/unique-handle forms).

**Important symbols/configuration**
- `IS_DISPATCHED(vk...)`: SFINAE gate enabling methods only when a dispatch table exposes that command.
- `Dispatch` template arg (`VULKAN_HPP_DEFAULT_DISPATCHER_TYPE`): selects function-pointer dispatch source.
- `VULKAN_HPP_DISABLE_ENHANCED_MODE`: switches between C-like pointer APIs and richer C++ overloads (`ResultValueType`, containers, typed returns).
- `VULKAN_HPP_NO_SMART_HANDLE`: disables `UniqueHandle<>` ownership-returning overloads.
- Common helper types: `ArrayProxy<>`, `Optional<>`, `ResultValue<>`, `ResultValueType<>`, `StructureChain<>`.
- Platform/beta gates: `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_FUCHSIA`, `VK_USE_PLATFORM_METAL_EXT`, `VK_USE_PLATFORM_OHOS`, `VK_ENABLE_BETA_EXTENSIONS`.

**Key API families present in this chunk**
- Ray tracing and AS flows (`KHR` + older `NV`): pipeline creation, shader group handles, acceleration structures.
- Synchronization/timing: timeline semaphore KHR, calibrated timestamps EXT, present timing/wait.
- Descriptor/buffer address/capture: buffer device address (`KHR`/`EXT`), descriptor buffer EXT, opaque capture descriptor data.
- Deferred host ops / pipeline introspection: deferred ops KHR, pipeline executable properties/statistics.
- Memory/layout utilities: maintenance4 requirement queries, map/unmap2, host image copy EXT.
- Vendor/platform-specific sets: INTEL performance query, HUAWEI subpass shading, ARM tensors, FUCHSIA handles/collections, CUDA kernel launch NV, Metal export EXT, optical flow NV, micromap EXT.

**Dependencies**
- Depends on Vulkan-Hpp core type system and generated handle/struct typedefs (`Pipeline`, `MicromapEXT`, `TensorARM`, etc.).
- Uses STL allocator/vector/pair heavily for enhanced overloads.
- Requires matching Vulkan SDK extension structs/enums and compile-time platform macros.

**Integration role**
- Serves as the typed façade layer between application code and Vulkan function pointers.
- Provides consistent create/destroy/query ergonomics and optional RAII ownership.
- Central for extension-heavy engines: this is where extension commands become callable C++ methods.

**Risks / caveats**
- Compile-time availability (`#if`/SFINAE) does not guarantee runtime extension enablement; callers still must check device extension support.
- Overload density can cause ambiguity/confusion (raw pointer vs enhanced vs unique-handle forms).
- Mixing `KHR` and legacy `NV` ray-tracing paths risks capability mismatch and maintenance debt.
- Incorrect allocator/lifetime handling still possible in non-RAII forms.
- This chunk ends mid-declaration (`vkBindOpticalFlowSessionImageNV`), so behavior/continuation details are incomplete here.

**Study notes**
- Read by pattern: each command usually appears in 2–4 forms: raw C-style, enhanced typed return, optional allocator variant, and `UniqueHandle` variant.
- Track macro guards first; they explain why APIs appear/disappear per build.
- For each extension family, map `create*`/`destroy*` + `get*`/`query*` pairs before diving into individual signatures.
- Treat `StructureChain<>` overloads as extensibility hooks for `pNext`-driven queries.
