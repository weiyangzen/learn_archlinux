## `sources/graphics/vulkan-headers/include/vulkan/vulkan_enums.hpp` (CHUNK `b19a0706…` 0–262144)

### Purpose
Generated Vulkan-Hpp enum/bitmask layer: maps C Vulkan constants (`VK_*`) into scoped C++ enums and typed flag wrappers. This chunk contains:
- Core generic flag infrastructure (`FlagTraits`, `Flags<T>`).
- Early large enum sets (`Result`, `StructureType`, `ObjectType`, `VendorId`, `Format`, etc.).
- Multiple bitmask enums + `using ...Flags = Flags<...>` + `FlagTraits` specializations.

### Important symbols and configuration
- `template <typename FlagBitsType> struct FlagTraits`:
  - Default `isBitmask = false`.
  - Specialized per bitmask enum with `isBitmask = true` and `allFlags`.
- `template <typename BitType> class Flags`:
  - Type-safe mask wrapper around enum bit types.
  - Implements relational, logical, and bitwise ops; explicit conversions to `bool` and mask type.
- Macro-gated behavior:
  - `VULKAN_HPP_HAS_SPACESHIP_OPERATOR`: switches comparison implementation (`<=>` vs legacy operators).
  - `VULKAN_HPP_FLAGS_MASK_TYPE_AS_PUBLIC`: controls `m_mask` visibility.
  - `VULKAN_HPP_CXX_MODULE`: include behavior for `<type_traits>`.
  - Platform/feature guards (`VK_USE_PLATFORM_*`, `VK_ENABLE_BETA_EXTENSIONS`) conditionally include enum entries.
- Representative enums in this chunk:
  - Status/types: `Result`, `StructureType`, `ObjectType`, `PhysicalDeviceType`.
  - Resource/format space: `Format`, `FormatFeatureFlagBits`, `ImageCreateFlagBits`, `ImageUsageFlagBits`, `ImageAspectFlagBits` (truncated).
  - Execution/sync-ish flags: `QueueFlagBits`, `ShaderStageFlagBits`, `PipelineStageFlagBits`, `SampleCountFlagBits`.

### Dependencies
- C++ stdlib: `std::underlying_type`.
- Vulkan C constants/types (`VK_*`, `Vk*Flags`) provided by Vulkan headers included upstream via `vulkan.hpp`.
- Generator pipeline: file is explicitly marked auto-generated from Khronos Vulkan XML registry.

### Integration role
- This is foundational typed API surface for Vulkan-Hpp users in the repo/vendor tree.
- Other headers/source files rely on these enums/flags for compile-time-safe Vulkan calls and struct initialization.
- Alias entries (`...KHR`, `...EXT`, etc.) preserve extension/core compatibility in client code.

### Risks / caveats
- **Generated file**: manual edits are brittle and likely overwritten on header regen/update.
- Platform macro gating can change visible enum members across targets, impacting portability and conditional compilation.
- Alias duplication (core + extension names for same value) can create normalization/serialization inconsistency if code compares names rather than numeric values.
- `Flags::operator~` depends on `FlagTraits<...>::allFlags`; if registry/generator misses bits, complement semantics may be incomplete.

### Study notes
- Focus on the reusable pattern: `EnumFlagBits` + `using Flags` + `FlagTraits::allFlags`, not the exhaustive constant lists.
- Treat this file as a mapping layer, not business logic.
- For understanding Vulkan evolution, `StructureType` is especially informative: it mirrors feature/extension growth and platform-specific branches.
- Chunk ends mid-`ImageAspectFlagBits`; remaining definitions are in later chunks.
