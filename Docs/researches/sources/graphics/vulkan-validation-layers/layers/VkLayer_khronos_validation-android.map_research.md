# Research: sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation-android.map

Source group: `group-022002-e1c50249e28e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/CMakeLists.txt`
- **Purpose:** Top-level build orchestration for validation layer binaries: utility static lib (`VkLayer_utils`) plus main layer module/shared lib (`vvl`) and generated artifacts.
- **Important symbols/config:** `LAYER_NAME`, `API_TYPE`-scoped generated sources, `USE_CUSTOM_HASH_MAP`, `USE_MIMALLOC`, `DEBUG_CAPTURE_KEYBOARD`, `BUILD_SELF_VVL`, `VVL_ENABLE_TRACY`.
- **Dependencies:** Vulkan CMake targets (`Vulkan::Headers`, `LayerSettings`, `SafeStruct`, `UtilityHeaders`), SPIRV-Tools, SPIRV-Headers, optional `phmap`, optional `mimalloc`, optional X11/XCB, optional Tracy via `FetchContent`, Python3 for settings generation.
- **Integration role:** Connects platform-specific symbol exports (`.def/.map/.exp`), builds/installs layer JSON from `VkLayer_khronos_validation.json.in`, and ensures generated setting files are prerequisites of `vvl`.
- **Risks:** Source list is huge and manual; easy to miss new files. Platform branches are delicate (Android page-size linker flag, Apple/iOS framework behavior, Windows DLL+JSON colocation). Link order note for `VkLayer_utils` affects allocator override correctness.
- **Study notes:** Treat this file as canonical for feature-gating and packaging behavior; check custom options and generated-file hooks before debugging runtime setting behavior.

## FILE: `sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation-android.map`
- **Purpose:** Android linker version script defining exported global symbols and hiding all others.
- **Important symbols/config:** Exports include core loader hooks plus Android-specific device layer enumeration symbols (`vkEnumerateDeviceLayerProperties`, `vkEnumerateDeviceExtensionProperties`).
- **Dependencies:** Used by Android linker option in `CMakeLists.txt` (`--version-script=...-android.map`).
- **Integration role:** Ensures ABI/symbol surface matches Vulkan loader expectations on Android.
- **Risks:** Drift from actual entrypoints can break loader-layer negotiation or leak symbols.
- **Study notes:** Compare with non-Android `.map` to understand platform ABI delta.

## FILE: `sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation.def`
- **Purpose:** Windows module-definition export list for DLL entrypoints.
- **Important symbols/config:** `LIBRARY VkLayer_khronos_validation`; exports loader-facing functions (`vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`, etc.).
- **Dependencies:** Consumed by MSVC link option `/DEF:...` (and as source for MinGW).
- **Integration role:** Controls exported symbol table for Windows build.
- **Risks:** Export mismatch with loader-required functions causes runtime layer load failures.
- **Study notes:** Keep aligned with `.map`/`.exp` and generated dispatch behavior.

## FILE: `sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation.exp`
- **Purpose:** Apple exported symbols list (underscore-prefixed) for linker `-exported_symbols_list`.
- **Important symbols/config:** `_vkGetInstanceProcAddr`, `_vkGetDeviceProcAddr`, etc.
- **Dependencies:** Used in Apple branch of `CMakeLists.txt`.
- **Integration role:** Restricts exported interface for macOS/iOS builds.
- **Risks:** Missing/extra symbol entries can cause loader resolution issues or symbol leakage.
- **Study notes:** Underscore naming reflects Mach-O symbol convention.

## FILE: `sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation.json.in`
- **Purpose:** Template for layer manifest JSON, including metadata, extension entrypoints, and full settings schema/presets.
- **Important symbols/config:** `@JSON_LAYER_NAME@`, `@JSON_LIBRARY_PATH@`, `api_version`, `features.presets`, deep settings tree (core, sync, GPU-AV, DebugPrintf, GPU dump, message formatting, deprecated enables/disables).
- **Dependencies:** `configure_file` in CMake; parsed by Vulkan loader and tooling (e.g., VkConfig) as authoritative setting contract.
- **Integration role:** Runtime discoverability and configuration API for the validation layer.
- **Risks:** Schema drift from parser code (`layer_options.cpp`) or generated validator (`layer_options_validation.h`); outdated `api_version` or URLs; preset semantics can affect user expectations/perf.
- **Study notes:** This file defines user-facing behavior more than code does; treat as product contract.

## FILE: `sources/graphics/vulkan-validation-layers/layers/VkLayer_khronos_validation.map`
- **Purpose:** Non-Android ELF version script for exported symbols.
- **Important symbols/config:** Exports only core loader-required entrypoints; hides everything else with `local: *;`.
- **Dependencies:** Used by default linker version-script path in `CMakeLists.txt`.
- **Integration role:** Keeps stable and minimal shared-object ABI on Linux/UNIX.
- **Risks:** Entry-point omissions break layer loading; too-broad exports increase ABI fragility.
- **Study notes:** Compare with Android map to see platform-specific export policy.

## FILE: `sources/graphics/vulkan-validation-layers/layers/layer_options.cpp`
- **Purpose:** Central runtime settings ingestion/normalization pipeline for validation behavior, from layer settings API, env/config, and legacy Vulkan feature structs.
- **Important symbols/config:** `ProcessConfigAndEnvSettings`, lookup maps (`VkValFeature*Lookup`, `Validation*Lookup`), `SetValidationFeatures/Flags`, debug report setup (`ProcessDebugReportSettings`), many `VK_LAYER_*` setting key constants, `HasCustomStypeInfo`.
- **Dependencies:** `vk_layer_settings.hpp` helper API (`vku*`), `DebugReport`, GPU-AV/SyncVal/GPU dump settings structs, hashing util for VUID/message filters, generated `layer_options_validation.h`.
- **Integration role:** Bridges manifest-defined settings into internal enable/disable arrays and subsystem-specific configs; also creates debug messenger callbacks and warning diagnostics for misconfigurations/deprecations.
- **Risks:** High complexity and precedence interactions (legacy vs new settings, DebugPrintf vs GPU-AV, report flags auto-adjustment). Easy regression area for defaults, compatibility namespaces, and warning semantics.
- **Study notes:** Follow control flow in order: create setting set → parse legacy/new keys → apply extension structs → reconcile feature interactions → configure reporting → emit warnings.

## FILE: `sources/graphics/vulkan-validation-layers/layers/layer_options.h`
- **Purpose:** Public internal interface/types for validation settings processing.
- **Important symbols/config:** `OBJECT_LAYER_NAME`, enums (`ValidationCheckDisables/Enables`, `DisableFlags`, `EnableFlags`), `ValidationDisabled/Enabled` arrays, `GlobalSettings`, `ConfigAndEnvSettings`, `ProcessConfigAndEnvSettings`.
- **Dependencies:** Vulkan headers and struct helper; forward declarations for settings/reporting components.
- **Integration role:** Defines shared settings model consumed across layer initialization and validation subsystems.
- **Risks:** Enum ordering must match helper maps/name vectors in `.cpp`; additions require synchronized updates.
- **Study notes:** `GlobalSettings` flags (`spirv_store/parse/const_fold`, `only_report_errors`) are key performance behavior toggles.

## FILE: `sources/graphics/vulkan-validation-layers/layers/layer_options_validation.h`
- **Purpose:** Generated validator for `VkLayerSettingsCreateInfoEXT` entries (recognized names, expected types, duplicate detection).
- **Important symbols/config:** `ValidateLayerSettingsProvided(...)`, string-comparison dispatch mapping setting names to `VkLayerSettingTypeEXT`.
- **Dependencies:** Generated by `scripts/generate_settings.py`; relies on constants declared in `layer_options.cpp/.h`.
- **Integration role:** Early warning system for bad app-provided layer settings before deep parsing.
- **Risks:** Generated file drift if generation step is skipped; hardcoded name/type table must track JSON/settings constants.
- **Study notes:** Warnings are non-fatal; parser may still continue with possibly mis-typed data.

## FILE: `sources/graphics/vulkan-validation-layers/layers/types.natvis`
- **Purpose:** Visual Studio Natvis debugger visualizers for custom containers.
- **Important symbols/config:** Visualizers for `small_vector<...>` and `sparse_container::small_range_map<...>`.
- **Dependencies:** MSVC debugging ecosystem; added to target sources in MSVC path.
- **Integration role:** Developer productivity only; no runtime behavior impact.
- **Risks:** If container internals change, debugger displays become misleading.
- **Study notes:** Helpful when debugging state tracking structures heavily using custom containers.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vk_layer_config.cpp`
- **Purpose:** Cross-platform environment variable access and platform build/runtime guards.
- **Important symbols/config:** `GetEnvironment`, `SetEnvironment`, Android property prefix logic (`debug.vvl.`), Android constructor `CheckAndroidVersion`, Apple compile-time platform macro checks.
- **Dependencies:** OS APIs (`getenv`, `GetEnvironmentVariable`, Android system properties/logging), Vulkan platform macros, Android NDK version macros.
- **Integration role:** Foundation utility used by settings/parser paths and platform safety checks before normal operation.
- **Risks:** Platform-specific branches can silently diverge; Android env/property compatibility behavior is subtle; `SetEnvironment` unsupported on Android (assert).
- **Study notes:** Android path intentionally differs from desktop env semantics and includes compatibility key exception.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vk_layer_config.h`
- **Purpose:** Minimal header exposing environment helpers.
- **Important symbols/config:** `GetEnvironment`, `SetEnvironment`.
- **Dependencies:** Used by settings code (`layer_options.cpp`) and possibly other utilities.
- **Integration role:** Simple abstraction boundary for platform-dependent env handling.
- **Risks:** Interface is tiny, but callers must remember Android `SetEnvironment` limitation.
- **Study notes:** Read with `.cpp` to understand behavior differences per OS.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vk_layer_settings.txt`
- **Purpose:** Generated default settings file for `VK_LAYER_KHRONOS_validation`, with comments and concrete key/value defaults.
- **Important symbols/config:** `khronos_validation.*` keys mirroring JSON schema and parser constants; defaults align with “standard” behavior.
- **Dependencies:** Generated by `generate_settings.py`; referenced by users/tools and compatibility namespace handling in settings API.
- **Integration role:** Human-editable baseline configuration input channel, parallel to env vars and `VkLayerSettingsCreateInfoEXT`.
- **Risks:** Can become stale if generation not rerun after schema changes; comments note dependency relationships are not fully represented.
- **Study notes:** Good quick reference for actual default toggles without traversing full JSON tree.

