# Research: sources/graphics/vulkan-tools/icd/VkICD_mock_icd.json.in

Source group: `group-021968-b7295e28797a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/icd/CMakeLists.txt`

- **Purpose**: Builds and optionally installs the Vulkan mock ICD shared library plus its loader JSON manifest.
- **Important symbols/config**:
  - `MOCK_ICD_NAME=VkICD_mock_icd`, `GENERATED=generated`.
  - `BUILD_MOCK_ANDROID_SUPPORT` toggles Android platform macros in non-Android builds.
  - Platform compile defs: `VK_USE_PLATFORM_*` chosen by OS and `BUILD_WSI_*` flags.
  - `INSTALL_ICD` gate prevents accidental system install by default.
  - JSON path variable `JSON_LIBRARY_PATH` differs for Win/macOS/Linux and install vs local usage.
- **Dependencies**:
  - CMake target `Vulkan::Headers`.
  - Input template `VkICD_mock_icd.json.in`.
  - Windows export definition file `${MOCK_ICD_NAME}.def`.
- **Integration role**:
  - Produces `libVkICD_mock_icd.(so|dylib)` or `VkICD_mock_icd.dll`.
  - Generates matching `VkICD_mock_icd.json` and copies it beside the built library for loader discovery.
  - Optional install places JSON under `.../vulkan/icd.d` (UNIX) or alongside DLL (Windows).
- **Risks**:
  - Early `return()` on `ANDROID OR MINGW` means no target at all on those environments.
  - Platform macro/WSI mismatch can hide required surface entry points at compile time.
  - Hardcoded runtime JSON path assumptions may break custom packaging layouts.
- **Study notes**:
  - This file encodes loader-facing packaging behavior; read it together with `.json.in` and `.def` to understand runtime loading.

## `sources/graphics/vulkan-tools/icd/README.md`

- **Purpose**: Explains intent and current status of the mock ICD for validation-layer-focused testing without real GPU hardware.
- **Important symbols/config**:
  - Activation via `VK_ICD_FILENAMES={BUILD_DIR}/icd/VkICD_mock_icd.json`.
  - Describes roadmap: null driver first, then entrypoint tracking/verification.
- **Dependencies**:
  - Operational dependency on Vulkan loader honoring `VK_ICD_FILENAMES`.
  - Implied dependency on validation-layer test suites (“LVL tests”).
- **Integration role**:
  - Serves as developer/operator guidance for selecting this ICD during tests.
  - Documents expected scope (testing aid, not full production ICD).
- **Risks**:
  - Status/checklist content can become stale versus source behavior.
  - “Temporary” tracking section may mislead if not maintained.
- **Study notes**:
  - Use README claims as intent, then verify against current code paths and test harness config.

## `sources/graphics/vulkan-tools/icd/VkICD_mock_icd.def`

- **Purpose**: Windows module-definition export list for mock ICD symbols.
- **Important symbols/config**:
  - Loader handshake exports: `vk_icdGetInstanceProcAddr`, `vk_icdGetPhysicalDeviceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion`.
  - Selected WSI/Surface exports (e.g., `vkCreateWin32SurfaceKHR`, surface query/destroy functions).
- **Dependencies**:
  - Consumed by MSVC linker via `/DEF:` set in CMake.
  - Must stay consistent with exported `extern "C"` functions in `mock_icd.cpp`.
- **Integration role**:
  - Controls exported ABI on Windows regardless of compiler visibility attributes.
- **Risks**:
  - Drift between `.def` and implementation can cause missing exports at runtime.
  - Platform-specific exports listed here may not reflect all conditional implementations.
- **Study notes**:
  - For Windows loader issues, diff `.def` exports against `vk_icd*` and WSI functions in `mock_icd.cpp`.

## `sources/graphics/vulkan-tools/icd/VkICD_mock_icd.json.in`

- **Purpose**: Template for Vulkan ICD manifest consumed by loader.
- **Important symbols/config**:
  - `file_format_version: 1.0.1`.
  - `ICD.library_path` templated by `@JSON_LIBRARY_PATH@`.
  - `ICD.api_version: 1.4.352` (hardcoded).
- **Dependencies**:
  - Configured by CMake `configure_file(...)`.
  - Runtime consumer is Vulkan loader.
- **Integration role**:
  - Connects loader to built mock ICD binary.
- **Risks**:
  - Hardcoded `api_version` can diverge from implemented feature level.
  - Incorrect `library_path` formatting is a common loader failure mode.
- **Study notes**:
  - Validate generated JSON in build output, not only template, because platform-specific substitutions differ.

## `sources/graphics/vulkan-tools/icd/mock_icd.cpp`

- **Purpose**: Exposes C ABI entry points required by Vulkan loader and delegates behavior to `vkmock` internals.
- **Important symbols/config**:
  - `vk_icdGetInstanceProcAddr`: sets loader interface fallback to v1 if negotiation not called.
  - `vk_icdNegotiateLoaderICDInterfaceVersion`: clamps requested version to `SUPPORTED_LOADER_ICD_INTERFACE_VERSION`.
  - `GetPhysicalDeviceProcAddr`: currently returns from global function map for any name (explicit TODO says overly broad).
  - Platform-conditional surface creation exports via `#ifdef VK_USE_PLATFORM_*`.
  - `EXPORT` visibility macro for GCC/SunPro.
- **Dependencies**:
  - `mock_icd.h` state variables and helpers.
  - `function_definitions.h` (function pointer map and implementation hooks).
  - Compile-time platform macros set by CMake.
- **Integration role**:
  - Primary boundary between Vulkan loader/validation tests and mock implementation internals.
  - Ensures key loader ICD negotiation and symbol dispatch pathways exist.
- **Risks**:
  - TODO in `GetPhysicalDeviceProcAddr` indicates spec-behavior gap (may return non-physical-device functions).
  - Global mutable state (`loader_interface_version`, negotiation flag) implies potential thread-order sensitivity.
  - Missing/disabled platform macros remove related exports and can break WSI tests.
- **Study notes**:
  - Start debugging loader interactions here, then trace delegated calls into generated/auxiliary function tables.

## `sources/graphics/vulkan-tools/icd/mock_icd.h`

- **Purpose**: Central mock ICD state and utility definitions used by implementation code.
- **Important symbols/config**:
  - Global synchronization/state: `global_lock`, `global_unique_handle`, loader negotiation globals.
  - Handle/object tracking maps for instances, physical devices, displays, memory, queues, command pools, buffers/images, swapchains.
  - `SUPPORTED_LOADER_ICD_INTERFACE_VERSION = 5`.
  - Utility functions:
    - `CreateDispObjHandle` / `DestroyDispObjHandle` (loader magic setup).
    - `SetLimits(...)` hardcodes many `VkPhysicalDeviceLimits`.
    - `SetBoolArrayTrue(...)`.
    - `GetImageSizeFromCreateInfo(...)` rough image-memory sizing with multiplane format handling.
- **Dependencies**:
  - Vulkan headers (`vulkan.h`, `vk_icd.h`) and Vulkan video codec headers.
  - `vk_typemap_helper.h`.
  - STL concurrency/containers.
- **Integration role**:
  - Shared in-memory model enabling deterministic, hardware-free behavior for validation-layer tests.
  - Provides fake capabilities/limits that higher layers consume as if from a real ICD.
- **Risks**:
  - Extensive global static state is vulnerable to cross-test contamination if reset is incomplete.
  - Memory-size logic is intentionally approximate (comment says pixel size assumption), may skew edge-case tests.
  - Hardcoded limits/capabilities can mismatch evolving Vulkan expectations.
- **Study notes**:
  - Treat this as the mock “device model”; when test behavior is unexpected, inspect these globals/limits first.



