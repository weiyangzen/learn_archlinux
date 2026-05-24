# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/valid_enum_values.cpp

Source group: `group-022081-12ee8221172e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/valid_enum_values.cpp`

**Purpose**
- Generated implementation of enum validation helpers for Vulkan stateless checks.
- Provides per-enum-type specializations of `stateless::Context::IsValidEnumValue(...)`.
- Also provides `GetEnumExtensions(...)` (which extension(s) make a gated enum legal) and `DescribeEnum(...)` (string conversion for diagnostics).

**Important symbols/configuration**
- `ValidValue` return contract:
  - `ValidValue::Valid`: enum token is usable in current context.
  - `ValidValue::NoExtension`: token exists but required extension is not enabled.
  - `ValidValue::NotFound`: token is unknown/unsupported for that enum type.
- `IsExtEnabled(extensions.<ext_flag>)` is the core runtime gate.
- `vvl::Extensions` return values in `GetEnumExtensions(...)` encode “what to enable” for error reporting.
- Compile-time feature guards:
  - `#ifdef VK_USE_PLATFORM_WIN32_KHR` for Win32-only enums.
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` for beta enums.
- Generated-file contract header: “DO NOT EDIT”, source of truth is `valid_enum_values_generator.py`.

**Dependencies**
- `stateless/stateless_validation.h` for `stateless::Context`, `ValidValue`, extension-state access.
- `<vulkan/vk_enum_string_helper.h>` for `string_Vk*` printers used by `DescribeEnum(...)`.
- Vulkan enum namespace and extension model from Vulkan headers/XML (indirectly via generator inputs).

**Integration role**
- Central lookup table layer for stateless parameter validation paths.
- Separates fast validity checks from richer error explanation:
  - `IsValidEnumValue(...)` decides validity state.
  - `GetEnumExtensions(...)` explains missing extension requirements.
  - `DescribeEnum(...)` formats enum names for messages.
- Supports detailed diagnostics distinguishing “invalid token” vs “valid token but missing extension”.

**Risks**
- Generator or spec-sync regressions can desynchronize:
  - `IsValidEnumValue(...)` and `GetEnumExtensions(...)` mappings.
  - Extension OR-logic correctness for multi-extension cases.
- Large switch-heavy generated TU increases compile size/time and review difficulty.
- Some `DescribeEnum(...)` specializations return `nullptr`; callers must be null-safe in diagnostics.
- Platform/beta guard paths may be under-tested on non-default build configurations.

**Study notes**
- Treat this file as generated data, not hand-authored logic; inspect generator and Vulkan registry inputs for root-cause analysis.
- For debugging enum validation issues, inspect the triad for the enum type:
  - `IsValidEnumValue(...)`
  - `GetEnumExtensions(...)`
  - `DescribeEnum(...)`
- Pay attention to multi-extension acceptance patterns (`A || B`) and equivalent multi-entry `vvl::Extensions` returns.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/valid_enum_values.h`

**Purpose**
- Generated declaration header for explicit template specializations of `stateless::Context::IsValidEnumValue(...)`.
- Serves as compile-time interface listing all enum types with specialized validation behavior.

**Important symbols/configuration**
- Exhaustive specialization declarations for many Vulkan enum types (`VkFormat`, `VkImageLayout`, `VkDynamicState`, etc.).
- Same compile-time guards as implementation:
  - `VK_USE_PLATFORM_WIN32_KHR`
  - `VK_ENABLE_BETA_EXTENSIONS`
- `NOLINTBEGIN/NOLINTEND` wraps generated declarations.

**Dependencies**
- Requires prior visibility of `stateless::Context`, `ValidValue`, and Vulkan enum types (via included headers in translation units that consume this header).
- Implementation linkage expected from the paired generated `.cpp`.

**Integration role**
- Stabilizes symbol declarations so call sites can use specialized enum validation without relying on implicit instantiation.
- Keeps interface synchronized with generated implementation for repository-wide stateless validation.

**Risks**
- Header/implementation mismatch if generation is partial or stale.
- Missing specialization declaration could force fallback behavior or cause linker/build issues depending on template setup.
- Build-flag-dependent declarations (`#ifdef`) can hide problems until specific platform/beta builds are run.

**Study notes**
- Use this header as a quick inventory of enum types covered by stateless validation.
- When adding new Vulkan enums/extensions, expected workflow is updating generator inputs and regenerating both `.h` and `.cpp` together.

