## CHUNK Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan.hpp` (chunk-aa6599955f3d-00003-of-00005)

### Purpose
This chunk is a generated metadata-heavy section of `vulkan.hpp` that does two main jobs:
1. Exposes extension constants (`*SpecVersion`, `*ExtensionName`) as C++ inline constants.
2. Defines `StructExtends<Child, Parent>` specializations used by Vulkan-Hpp enhanced mode to model valid `pNext` extension chains at compile time.

### Important Symbols / Configuration
- `VULKAN_HPP_CONSTEXPR_INLINE`: wraps Vulkan C macros into C++ constants.
- `VULKAN_HPP_DEPRECATED(...)`: marks deprecated extensions and directs replacements.
- `VULKAN_HPP_NAMESPACE`: namespace wrapper for all bindings.
- `#if defined(VK_USE_PLATFORM_*)`: platform-gated declarations (Win32, Metal, Android, Fuchsia, QNX, etc.).
- `#if defined(VK_ENABLE_BETA_EXTENSIONS)`: opt-in beta extension surface.
- `#if !defined(VULKAN_HPP_DISABLE_ENHANCED_MODE)`: gates enhanced-mode traits like `StructExtends`.
- Includes at boundary:
  - `<vulkan/vulkan_handles.hpp>`
  - `<vulkan/vulkan_structs.hpp>`
  - `<vulkan/vulkan_funcs.hpp>`

### Dependencies
- Depends on Vulkan C macro definitions (`VK_*_SPEC_VERSION`, `VK_*_EXTENSION_NAME`) from lower-level Vulkan headers.
- Depends on Vulkan-Hpp type declarations in `vulkan_handles.hpp`/`vulkan_structs.hpp` for template specialization targets.
- Relies on compile-time macro environment (platform + beta flags) to shape visible API.

### Integration Role
- Acts as a compatibility/index layer between raw Vulkan extension macros and typed C++ API usage.
- `StructExtends` table is foundational for safe `pNext` composition in enhanced mode, especially for feature/property query chains and pipeline/descriptor extension structs.
- Encodes cross-version migration hints via deprecation annotations (e.g., NV/KHR/EXT replacement paths).

### Risks
- Large generated surface can hide subtle platform mismatches: missing `VK_USE_PLATFORM_*` or beta flags silently remove symbols.
- Deprecation aliases remain available; consumers may unknowingly target obsolete extension paths.
- If enhanced mode is disabled, compile-time chain guidance from `StructExtends` is unavailable.
- Manual edits are fragile; this file is likely regenerated from Vulkan XML and should not be hand-maintained.

### Study Notes
- Read this section as schema, not logic: it maps capability names and legal struct-chain relationships.
- For any extension workflow, confirm three things together:
  1. extension name/version constant exists,
  2. required feature/property structs exist,
  3. `StructExtends` links the struct to the expected parent (`PhysicalDeviceFeatures2`, `DeviceCreateInfo`, `*CreateInfo`, etc.).
- Deprecated markers here are useful migration breadcrumbs when updating old Vulkan code paths.
