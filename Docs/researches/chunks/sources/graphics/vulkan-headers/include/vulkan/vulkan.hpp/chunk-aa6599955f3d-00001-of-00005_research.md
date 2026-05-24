## CHUNK Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan.hpp` (bytes 0-262144)

### Purpose
This chunk is the front/early-middle of the generated C++ Vulkan binding header (`vulkan.hpp`). It establishes:
- Core compile-time configuration and platform hygiene.
- C++ convenience abstractions over C Vulkan types/APIs.
- Dispatch infrastructure scaffolding for static/dynamic function loading.
- A large generated wrapper surface mapping C Vulkan entrypoints to C++ member calls.

### Important Symbols and Configuration
- `VULKAN_HPP_STATIC_ASSERT( VK_HEADER_VERSION == 352, ... )`: hard version lock between this C++ header and included C header.
- Feature/control macros shaping API surface:
  - `VULKAN_HPP_DISABLE_ENHANCED_MODE`
  - `VULKAN_HPP_NO_EXCEPTIONS`
  - `VULKAN_HPP_SUPPORT_SPAN`
  - `VULKAN_HPP_NO_SMART_HANDLE`
  - `VULKAN_HPP_DISPATCH_LOADER_DYNAMIC`
  - `VK_NO_PROTOTYPES`, `VK_ONLY_EXPORTED_PROTOTYPES`
  - Platform gates like `VK_USE_PLATFORM_XLIB_KHR`, `VK_USE_PLATFORM_WIN32_KHR`, etc.
- Macro collision cleanup:
  - `major`, `minor`, `MemoryBarrier`, `True`, `False` are undefined/redeclared to avoid system header clashes.
- Core utility types:
  - `ArrayWrapper1D`, `ArrayWrapper2D`
  - `ArrayProxy`, `ArrayProxyNoTemporaries`, `StridedArrayProxy`
  - `Optional<RefType>`
  - `StructureChain<...>` plus validation helpers (`StructExtends`, `IsPartOfStructureChain`, `StructureChainValidation`)
  - `UniqueHandle<Type, Dispatch>` and `uniqueToRaw`
- Dispatch traits infra:
  - `DECLARE_IS_DISPATCHED(...)` generated `has_vk...` traits for many Vulkan commands.
  - `DispatchLoaderBase`, `DispatchLoaderStatic` wrappers.

### Dependencies
- Direct dependency on C Vulkan API: `<vulkan/vulkan.h>`.
- Vulkan-Hpp macro config header: `<vulkan/vulkan_hpp_macros.hpp>`.
- Standard library heavy use: `array`, `tuple`, `vector`, `string`, `string_view`, `compare`, `system_error`, optional `span`.
- ABI/layout assumptions for Vulkan structs/chains (`pNext`, `VkBaseInStructure`, `VkBaseOutStructure`).

### Integration Role
- This file is the central C++ API façade for projects using Vulkan-Hpp.
- Utility wrappers (`ArrayProxy`, `StructureChain`, `UniqueHandle`) power ergonomic “enhanced mode” call signatures and RAII semantics.
- `DispatchLoaderStatic` provides callable method-based access to Vulkan functions, including core versions and extensions gated by macros/platform.
- Generated `has_vk*` traits likely support SFINAE/static dispatch selection elsewhere in the same header.

### Risks and Sharp Edges
- Version coupling risk: `VK_HEADER_VERSION` mismatch causes compile failure.
- Macro/environment sensitivity: behavior changes significantly with compile definitions.
- Lifetime hazards:
  - `ArrayProxy` can reference temporaries (explicitly noted); misuse can dangle pointers.
  - `ArrayProxyNoTemporaries` exists to reduce this risk but requires lvalue semantics.
- `StructureChain` correctness depends on compile-time `StructExtends` specializations and runtime `pNext` linking discipline.
- `UniqueHandle` destruction correctness depends on `UniqueHandleTraits` deleter definitions and valid dispatch context.
- Large generated surface increases compile time and potential ODR/build-flag inconsistency issues across translation units.

### Study Notes
- Read this header as generated layers:
  1. Config/macro hygiene
  2. Generic helper types
  3. Structure-chain machinery
  4. Handle/RAII helpers
  5. Dispatch traits and loaders
  6. Massive generated entrypoint wrappers
- For debugging call-availability issues, inspect:
  - compile flags (`VK_NO_PROTOTYPES`, enhanced mode toggles)
  - platform macros (`VK_USE_PLATFORM_*`)
  - whether static vs dynamic dispatch path is selected.
- This chunk ends mid-wrapper section (truncated near `VK_AMDX_shader_enqueue`), so full dispatch/type relationships continue in later chunks.
