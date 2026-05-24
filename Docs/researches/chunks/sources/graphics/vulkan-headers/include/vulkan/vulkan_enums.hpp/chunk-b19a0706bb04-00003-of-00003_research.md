## File: `sources/graphics/vulkan-headers/include/vulkan/vulkan_enums.hpp` (chunk `b19a0706bb04-00003-of-00003`)

### Purpose
This tail chunk is the extension-heavy end of Vulkan-Hpp enum bindings: strongly-typed `enum class` wrappers, `Flags<>` aliases, and `FlagTraits<>` specializations for many KHR/EXT/NV/ARM/QCOM/VALVE/LUNARG features, plus a legacy object-type mapping helper for debug reporting.

### Important symbols / configuration
- Repeating pattern:
  - `enum class XxxFlagBits... : Vk...Flags...`
  - `using XxxFlags... = Flags<XxxFlagBits...>;`
  - `template <> struct FlagTraits<XxxFlagBits...> { isBitmask, allFlags, WrappedType(optional) }`
- Platform/beta guards:
  - `#if defined(VK_USE_PLATFORM_...)` (`IOS_MVK`, `MACOS_MVK`, `FUCHSIA`, `METAL_EXT`, `DIRECTFB_EXT`, `SCREEN_QNX`, `OHOS`, `UBM_SEC`, etc.)
  - `#if defined(VK_ENABLE_BETA_EXTENSIONS)` for provisional enums.
- Cross-extension aliases (compat shims), e.g.:
  - `using ...NV = ...KHR`, `using ...EXT = ...KHR`.
- Type-trait block for layer settings:
  - `CppType<LayerSettingTypeEXT, ...>` specializations and `isSameType<T>(LayerSettingTypeEXT)`.
- Runtime helper:
  - `debugReportObjectType(ObjectType)` maps modern `ObjectType` to legacy `DebugReportObjectTypeEXT`, returning `eUnknown` for unsupported/new objects.

### Dependencies
- Depends on Vulkan C constants/types (`VK_*`, `Vk*`) from Vulkan headers.
- Depends on Vulkan-Hpp core templates/types/macros: `Flags`, `FlagTraits`, `CppType`, `Bool32`, `ObjectType`, `DebugReportObjectTypeEXT`, `VULKAN_HPP_ASSERT`.
- Generated from Vulkan registry metadata (`vk.xml`) conventions.

### Integration role
- Provides the typed enum/bitmask vocabulary used throughout Vulkan-Hpp APIs.
- Enables compile-time safety and operator support for flag enums.
- Keeps backward compatibility across renamed/promoted extension tokens (KHR/EXT/NV aliases).
- Supplies a bridge for old `VK_EXT_debug_report` pathways via `debugReportObjectType`.

### Risks
- Many flags/enums are extension/platform-specific; compile-time presence does not guarantee runtime feature support.
- Alias-heavy KHR/EXT/NV duplication can cause confusion during logging/comparisons.
- `allFlags` includes “default/none” style values in some enums; treat as generated convenience, not always semantic “all valid runtime options”.
- `debugReportObjectType` has many `eUnknown` fallbacks and asserts on unknown `ObjectType`; can lag when new object types are added.
- `LayerSettingTypeEXT::eString` maps to `char *` (not `const char *`), which may need care at API boundaries.

### Study notes
- Treat this file as generated; avoid manual edits unless regenerating Vulkan-Hpp.
- For feature use, pair enum availability with extension enablement and feature/property structs.
- Prefer `VK_EXT_debug_utils` paths in new code; `debugReportObjectType` exists mainly for legacy interop.
- When updating Vulkan headers, re-check this mapping/helper area for new object types and alias churn.
