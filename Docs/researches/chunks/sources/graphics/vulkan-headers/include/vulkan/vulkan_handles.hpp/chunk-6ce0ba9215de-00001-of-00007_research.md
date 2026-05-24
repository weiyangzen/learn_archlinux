## CHUNK Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan_handles.hpp` (bytes 0–262144)

### Purpose
- Generated C++ Vulkan-Hpp handle layer scaffold.
- Declares a large set of Vulkan struct/union forward declarations (core + many extensions), handle class forward declarations, RAII unique-handle traits/aliases, and concrete wrapper classes for Vulkan handles.
- Starts the `CommandBuffer` wrapper API surface (method declarations for `vkCmd*`/`vk*` commands).

### Important symbols and configuration
- Namespace/visibility macros: `VULKAN_HPP_EXPORT`, `VULKAN_HPP_NAMESPACE`.
- Include behavior: IWYU pragma marks this header as private behind `vulkan/vulkan.hpp`.
- Feature/ABI toggles:
  - `VULKAN_HPP_NO_SMART_HANDLE` controls `UniqueHandleTraits` and `Unique*` aliases.
  - `VULKAN_HPP_DISABLE_ENHANCED_MODE` controls raw-pointer vs `ArrayProxy`/enhanced overloads.
  - `VULKAN_HPP_HANDLES_MOVE_EXCHANGE` controls move semantics style.
  - `VULKAN_HPP_TYPESAFE_CONVERSION` and `VULKAN_HPP_TYPESAFE_EXPLICIT` govern implicit/explicit C-handle conversions.
  - `VK_USE_64_BIT_PTR_DEFINES` enables `CppType<VkX, VK_NULL_HANDLE>` mappings.
  - Platform/beta guards (`VK_USE_PLATFORM_*`, `VK_ENABLE_BETA_EXTENSIONS`) gate extension-specific declarations.
- Type mapping infrastructure:
  - `isVulkanHandleType<T>`
  - `CppType<ObjectType,...>` and `CppType<DebugReportObjectTypeEXT,...>`
- RAII policy via `UniqueHandleTraits<Handle, Dispatch>::deleter` using `detail::ObjectDestroy/ObjectFree/PoolFree/ObjectRelease/DummyDestroy`.

### Dependencies
- Depends on Vulkan C API types/enums/macros (`Vk*`, `ObjectType`, flags, `VK_NULL_HANDLE`, etc.).
- Depends on Vulkan-Hpp support templates/macros (`UniqueHandle`, `ArrayProxy`, dispatch macros, `ResultValueType`, `detail::*` deleters).
- Generated from Vulkan XML registry; strongly coupled to registry version and generator logic.

### Integration role
- Central type-declaration backbone for the C++ bindings: other headers can refer to handles/structs without full definitions.
- Bridges raw Vulkan handles and C++ wrappers (conversion operators, null-state checks).
- Defines ownership/destruction semantics for RAII handles, critical for safe resource management.
- Exposes dispatch-enabled command wrapper declarations on `CommandBuffer`, enabling typed C++ command recording.

### Risks and caveats
- Generated mega-header size increases parse/compile cost.
- Heavy macro gating can produce different visible APIs across builds/platforms; portability issues if assumptions differ.
- `UniqueHandleTraits` deleter correctness is lifecycle-critical; wrong parent/dispatch context can cause invalid destruction.
- Extension churn can produce alias duplication/renames; readers must track `using ...KHR/...EXT = ...` carefully.
- This chunk is partial: many declarations (notably `CommandBuffer`) are truncated mid-signature, so behavioral conclusions are limited to API shape, not implementation.

### Study notes
- Read this file as “API index + wrapper declarations,” not hand-authored logic.
- For real behavior, follow:
  1. handle class method definitions in later parts of this header or companion generated headers,
  2. `detail::*` deleter implementations,
  3. dispatcher setup (`VULKAN_HPP_DEFAULT_DISPATCHER_TYPE` and `IS_DISPATCHED(...)` mechanics).
- When auditing extension usage, focus on aliases and preprocessor guards first; they determine what types exist in a given build.
