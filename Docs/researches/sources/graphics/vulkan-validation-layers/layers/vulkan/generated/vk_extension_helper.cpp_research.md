# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/vk_extension_helper.cpp

Source group: `group-022083-98714b9ede6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/vk_extension_helper.cpp`

- **Purpose**: Generated implementation that converts Vulkan extension strings into internal `vvl::Extension` enums and builds authoritative enablement/requirement state for instance/device extensions.
- **Important symbols/config**
  - `GetExtension(std::string)`: giant string→enum lookup; unknown strings return `vvl::Extension::Empty`.
  - `GetInstancePromotionInfoMap()` / `GetDevicePromotionInfoMap()`: API-version promotion tables (e.g., `VK_API_VERSION_1_1` promotes specific KHR extensions).
  - `GetInstanceVersionMap()` / `GetDeviceVersionMap()`: maps `VK_VERSION_1_x` to extension-state member pointers.
  - `InstanceExtensions` / `DeviceExtensions` constructors: normalize API version, apply promoted extensions, then apply explicit `CreateInfo` extensions with precedence.
  - Device-only workaround block for `VK_EXT_shader_object` interactions sets related dynamic-state extensions to `kEnabledByInteraction`.
  - `GetInstanceInfoMap()` / `GetDeviceInfoMap()`: extension enum→`Info(state pointer, requirements)` dependency graph, with platform/beta `#ifdef` gating.
- **Dependencies**
  - `vk_extension_helper.h` data model (`ExtEnabled`, `Info`, structs).
  - Vulkan types/constants (`Vk*CreateInfo`, extension name macros, API version macros).
  - `vvl` container wrappers (`unordered_map`, `unordered_set`), `APIVersion` helpers.
- **Integration role**
  - Central extension-resolution backend used by validation logic to answer “supported/enabled/by what mechanism” and “what prerequisite extension/version is missing.”
- **Risks**
  - Generated file: manual edits are overwritten.
  - Very large static maps increase binary/data footprint.
  - Compile-time platform guards can change requirement maps per build target.
  - Silent fallback (`Empty`) for unknown strings can mask typo/source-data issues unless callers check.
  - Temporary shader-object interaction workaround may diverge from future upstream behavior.
- **Study notes**
  - For enablement bugs: inspect constructor flow order (promotion first, create-info override second).
  - For dependency/VUID issues: inspect `Get*InfoMap()` requirement vectors for the extension.
  - For cross-platform discrepancies: check which `VK_USE_PLATFORM_*`/`VK_ENABLE_BETA_EXTENSIONS` macros were enabled at compile time.
  - For upstream changes: follow `extension_helper_generator.py` and Vulkan registry updates.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/vk_extension_helper.h`

- **Purpose**: Generated declarations/types for extension state tracking and classification used across validation layers.
- **Important symbols/config**
  - `ExtEnabled` enum: `kNotSupported`, `kNotEnabled`, `kEnabledByCreateinfo`, `kEnabledByApiLevel`, `kEnabledByInteraction`.
  - Helper predicates: `IsExtEnabled`, `IsExtSupported`, `IsExtEnabledByCreateinfo`.
  - `PromotedExtensionInfoMap` typedef and promotion-map accessors.
  - `InstanceExtensions` and `DeviceExtensions` structs: one `ExtEnabled` field per extension/feature version.
  - Nested `Requirement` + `Info` types: member-pointer based dependency representation.
  - `IsInstanceExtension()` / `IsDeviceExtension()`: constexpr classification switches for enum domain checks.
- **Dependencies**
  - `<vulkan/vulkan.h>` for Vulkan constants/types.
  - `generated/vk_api_version.h` for `APIVersion`.
  - `generated/error_location_helper.h` for `vvl::Extension` enum.
  - `containers/custom_containers.h` for `vvl` container aliases.
- **Integration role**
  - Acts as the shared schema for extension bookkeeping consumed by validation checks and by the `.cpp` initialization logic.
- **Risks**
  - Dual large switch/classification lists must stay synchronized with enum generation.
  - Pointer-to-member model is efficient but brittle if generated fields or names drift.
  - Build-flag/platform-specific extension fields can be present but effectively unreachable in some builds.
- **Study notes**
  - Treat this file as data schema, not business logic.
  - When adding/diagnosing extension support, verify three aligned pieces: enum value, struct field, and map entries in `.cpp`.
  - Prefer debugging via `GetInfo()` + helper predicates instead of raw field checks to keep behavior consistent.

