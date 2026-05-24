# Research: sources/graphics/vulkan-loader/tests/framework/framework_config.h.in

Source group: `group-021938-fb446c72d52e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/tests/framework/CMakeLists.txt`
- **Purpose**: Builds the test framework core targets and generates a per-config header that exposes resolved runtime paths to test binaries.
- **Important symbols/configuration**:
  - `configure_file(...)` + `file(GENERATE ...)` produce `framework_config_$<CONFIG>.h` from `framework_config.h.in`.
  - `FRAMEWORK_CONFIG_HEADER_PATH` is a generator-expression path used by other targets to include the right config header.
  - `AddSharedLibrary(...)` helper standardizes shared test binary creation, links `testing_framework_util`, adds `VK_NO_PROTOTYPES`, and attaches `.def` exports on Windows.
  - Subdirs: `util`, `data`, `shim`, `icd`, `layer`.
  - `testing_dependencies` static lib links `gtest`, `Vulkan::Headers`, `testing_framework_util`, `shim-library`.
- **Dependencies**: CMake generator expressions, GTest, Vulkan headers, platform-specific export definition files.
- **Integration role**: Central build orchestrator for framework components consumed by loader tests.
- **Risks**:
  - Build correctness depends on generated header path propagation; miswired compile defs can break runtime path lookup.
  - Windows export `.def` naming must stay consistent with target names.
- **Study notes**: When adding new ICD/layer variants, update both component CMake and `framework_config.h.in` so tests can locate artifacts.

## `sources/graphics/vulkan-loader/tests/framework/README.md`
- **Purpose**: Describes the loader test framework architecture, setup, and extension workflow.
- **Important symbols/configuration**:
  - Enable tests with `BUILD_TESTS=ON`; dependency bootstrap with `UPDATE_DEPS=ON`.
  - Optional `LOADER_ENABLE_ADDRESS_SANITIZER` (Linux/macOS).
  - Main executable noted: `test_regression`; can run via `ctest --output-on-failure`.
  - Documents ICD/layer variant pattern via compile-time export macros and per-variant binaries.
  - Explains shim strategy differences across Linux/macOS/Windows (Detours on Windows).
- **Dependencies**: `googletest`, `Detours` (Windows), filesystem-heavy manifest/binary staging.
- **Integration role**: Operational guide for contributors extending test binaries, manifests, and shim behavior.
- **Risks**:
  - Explicit warning: framework is not parallel-test safe due to shared filesystem/state manipulation.
  - Cross-platform interception behavior can diverge if shim overrides are incomplete.
- **Study notes**: Use this as the authoritative “how to add a new ICD/layer config” checklist (source edits, CMake target, `.def`, `framework_config.h.in` path macro).

## `sources/graphics/vulkan-loader/tests/framework/framework_config.h.in`
- **Purpose**: Template header converted at build time into concrete absolute/derived paths for framework binaries and data.
- **Important symbols/configuration**:
  - Core path macros: `FRAMEWORK_VULKAN_LIBRARY_PATH`, `SHIM_LIBRARY_NAME`, multiple `TEST_ICD_PATH_*`, `TEST_LAYER_PATH_*`.
  - Test data macros: `COMPLEX_JSON_FILE`, `FUZZER_OUTPUT_JSON_FILE`, `CLUSTERFUZZ_TESTCASE_DIRECTORY`.
  - Platform dummy-binary macros and normalized selectors: `CURRENT_PLATFORM_DUMMY_BINARY_WRONG_TYPE`, `CURRENT_PLATFORM_DUMMY_BINARY_BAD`.
- **Dependencies**: CMake `$<TARGET_FILE...>` and source/binary dir substitutions.
- **Integration role**: Bridges CMake target graph to runtime test code without hardcoding build-tree specifics.
- **Risks**:
  - Macro typo is present in name: `TEST_ICD_PATH_VERSION_7_WIHTOUT_EXPORTS` (spelling consistency hazard).
  - Any target rename breaks generated macros unless this template is updated.
- **Study notes**: This file is a contract between CMake and C++ tests; update in lockstep with any new test ICD/layer targets.

## `sources/graphics/vulkan-loader/tests/framework/test_environment.cpp`
- **Purpose**: Implements the runtime harness that builds isolated Vulkan loader test environments (ICDs, layers, manifests, env vars, shim routing).
- **Important symbols/configuration**:
  - RAII wrappers: `InstWrapper`, `DeviceWrapper`, debug-utils helpers.
  - `PlatformShimWrapper` initializes platform shim and logging interception.
  - `FrameworkEnvironment` constructor sets secure/unsecure manifest redirections across OS-specific paths and env-var modes.
  - `add_icd` / `add_layer_impl` copy binaries, write manifests, configure discovery via env vars/registry/shim redirects.
  - Loader settings serialization via `get_loader_settings_file_contents(...)` and write/update/remove methods.
  - `create_surface(...)` selects platform-specific surface creation entry points at compile time.
  - Sanitizer hooks (`__ubsan_on_report`, `__asan_on_error`, `__tsan_on_report`) fail tests on sanitizer reports.
- **Dependencies**: `test_environment.h`, JSON writer, shim API, dynamic library loader, folder manager, Vulkan dispatch wrappers, GTest.
- **Integration role**: Core execution substrate used by tests to model loader discovery behaviors and assert outcomes deterministically.
- **Risks**:
  - `DeviceWrapper::~DeviceWrapper()` always calls `vkDestroyDevice(dev, ...)` without null guard.
  - In `add_icd`, Unix `shimmed_manifest_path` mapping for `generic` vs `unsecured_generic` appears reversed relative to layer logic (potential path-accounting bug or at least a review hotspot).
  - Heavy global/env/path mutation means ordering and cleanup correctness are critical.
- **Study notes**: This file encodes most behavior-driven test setup semantics; study `ManifestDiscoveryType` handling first when debugging discovery-related failures.

## `sources/graphics/vulkan-loader/tests/framework/test_environment.h`
- **Purpose**: Declares the full testing harness API and helper types used by framework tests.
- **Important symbols/configuration**:
  - Assertion utilities for Vulkan handle validity/equality/permutation checks.
  - RAII wrappers: `InstWrapper`, `DeviceWrapper`, generic `WrappedHandle`.
  - Debug capture types: `DebugUtilsLogger`, `DebugUtilsWrapper`.
  - Builder-style config structs: `ManifestOptions`, `FrameworkSettings`, `LoaderSettings*`, `AppSpecificSettings`.
  - `TestBinaryHandle` template binds loaded shared objects to exported getter/reset function pointers.
  - `FrameworkEnvironment` public API for adding ICDs/layers, writing settings/manifests, querying loaded test binaries, and extension/layer enumeration.
  - Env vars wrapped explicitly (`VK_DRIVER_FILES`, `VK_LAYER_PATH`, `VK_ADD_*`, filter vars, and Unix HOME/XDG vars).
- **Dependencies**: GTest, Vulkan utility headers (`dispatch_table`, wrappers, manifest builders), shim/icd/layer test interfaces, generated result-string helper.
- **Integration role**: Main interface consumed by actual regression tests; cpp file provides implementation.
- **Risks**:
  - API assumes strong lifecycle ordering (non-copyable, non-movable environment).
  - Multiple convenience wrappers hide global side effects; misuse can introduce flaky stateful tests.
- **Study notes**: Treat `FrameworkEnvironment` + `ManifestOptions` as the primary DSL for constructing test scenarios; most test intent should be expressible through these abstractions.

