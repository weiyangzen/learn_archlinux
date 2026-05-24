# Research: sources/graphics/vulkan-loader/tests/framework/icd/CMakeLists.txt

Source group: `group-021945-12a038212ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-loader/tests/framework/icd/CMakeLists.txt`

- **Purpose**: Builds multiple test ICD shared libraries from the same `test_icd.cpp`, each with different exported entrypoint behavior to exercise Vulkan loader interface/version paths.
- **Important symbols/configuration**:
  - `TEST_ICD_VERSION_2_DEFINES`: common macro set enabling `vk_icdNegotiateLoaderICDInterfaceVersion` + `vk_icdGetInstanceProcAddr`.
  - `AddSharedLibrary(...)`: custom build helper (defined elsewhere) used to create variants like `test_icd_export_none`, `test_icd_version_7`, etc.
  - Per-target `DEFINITIONS` toggle exports such as:
    - `TEST_ICD_EXPORT_ICD_GIPA`
    - `TEST_ICD_EXPORT_NEGOTIATE_INTERFACE_VERSION`
    - `TEST_ICD_EXPORT_ICD_GPDPA`
    - `TEST_ICD_EXPORT_ICD_ENUMERATE_ADAPTER_PHYSICAL_DEVICES`
    - `TEST_ICD_EXPORT_VERSION_7`
  - Unicode target/output name (`🌋`) explicitly tests non-ASCII library naming.
- **Dependencies**: depends on test framework CMake helpers (`AddSharedLibrary`, DEF files like `test_icd_7`) and `test_icd.cpp`.
- **Integration role**: matrix generator for loader tests; lets test suite load distinct ICD binaries to validate symbol discovery and interface negotiation behavior.
- **Risks**:
  - Heavy macro-driven behavior coupling: wrong macro set can silently invalidate a test scenario.
  - Unicode output test can expose platform/toolchain filesystem/loader edge cases.
- **Study notes**: map each target name to the macro combination and expected exported symbols before debugging loader-side failures.

---

## FILE: `sources/graphics/vulkan-loader/tests/framework/icd/test_icd.cpp`

- **Purpose**: Implements a configurable fake Vulkan ICD used by loader tests, including entrypoints, dispatch/proc-addr routing, interface negotiation, WSI, and many extension/core stubs.
- **Important symbols/configuration**:
  - Global `TestICD icd;` is shared mutable state for all calls.
  - Compile-time export switches (`TEST_ICD_EXPORT_*`, `TEST_ICD_EXPORT_VERSION_7`) control which public symbols are emitted.
  - Exported test helpers:
    - `get_test_icd_func()`
    - `reset_icd_func()`
  - Key dispatch stack:
    - `base_get_instance_proc_addr`
    - `get_instance_func`
    - `get_physical_device_func`
    - `get_device_func`
    - exported `vkGetInstanceProcAddr` or `vk_icdGetInstanceProcAddr`
  - Interface negotiation: `test_vk_icdNegotiateLoaderICDInterfaceVersion` updates `icd.interface_version_check` and returns compatibility status.
  - Utility patterns:
    - `FillCountPtr` templates for Vulkan enumerate-style APIs.
    - handle conversion helpers for non-dispatchable handles.
    - extension gating via `IsInstanceExtensionSupported/Enabled` and per-device extension checks.
- **Dependencies**:
  - Internal headers: `test_icd.h`, `equality_helpers.h`.
  - Vulkan types/macros and platform WSI compile flags (`VK_USE_PLATFORM_*`, `WIN32`).
  - Test framework types from included headers (`DispatchableHandle`, `DeviceCreateInfo`, etc. via `test_icd.h`).
- **Integration role**:
  - Simulates driver behavior under controlled conditions for loader tests.
  - Allows tests to validate symbol lookup ordering, extension-conditional exports, pNext propagation, WSI path behavior, and error code handling.
- **Risks**:
  - Many functions intentionally `assert`/`abort` on invalid test paths; misuse causes hard test termination.
  - Global mutable state means ordering/reset discipline is critical across tests.
  - Some stub behavior is intentionally non-realistic (e.g., simplified handle generation, intentionally reversed adapter enumeration order on Win32).
  - Several functions lock and call helpers that also lock; safe here due to `recursive_mutex`, but easy to break if mutex type changes.
- **Study notes**:
  - Start with exported symbol block at end to understand per-library ABI.
  - Then trace `base_get_instance_proc_addr` for loader call flow.
  - Treat WSI and extension entrypoint exposure as state-driven, not purely compile-time.
  - Cross-check expectations against `TestICD` fields in `test_icd.h` (that is where scenario knobs live).

---

## FILE: `sources/graphics/vulkan-loader/tests/framework/icd/test_icd.h`

- **Purpose**: Defines the test ICD data model and configuration surface used by `test_icd.cpp` and tests to script fake driver capabilities/behavior.
- **Important symbols/configuration**:
  - Enums capturing loader/ICD call flow state:
    - `CalledICDGIPA`
    - `CalledNegotiateInterface`
    - `InterfaceVersionCheck`
  - `PhysicalDevice`: builder-style container for properties/features/extensions/WSI/display/tooling/custom functions plus created-device tracking.
  - `PhysicalDeviceGroup`: grouping metadata for `vkEnumeratePhysicalDeviceGroups`.
  - `TestICD`: central mutable state including:
    - export/exposure toggles (`exposes_*`)
    - interface version bounds (`min_icd_interface_version`, `max_icd_interface_version`)
    - API version and extension/layer lists
    - physical device map and ordering helpers
    - runtime handles (instance/device/surface/swapchain/messenger/etc.)
    - proc-addr customization lists (`custom_instance_functions`, per-physical-device functions)
    - return-code injection knobs for enumeration calls
  - Helper APIs:
    - `setup_WSI(...)` to enable standard WSI test configuration.
    - `GetVkInstanceCreateInfo()` to synthesize create info from stored layer/extension sets.
- **Dependencies**:
  - Framework utilities/macros: `util/dispatchable_handle.h`, `util/platform_wsi.h`, `util/functions.h`, `layer/layer_util.h`.
  - C++ STL containers, mutex, filesystem.
- **Integration role**:
  - Serves as contract between tests and fake ICD implementation: tests mutate `TestICD`, runtime entrypoints consume that state to emulate driver behavior.
- **Risks**:
  - Highly stateful global model can hide coupling between tests if reset is missed.
  - Builder-macro heavy API can obscure defaults unless inspected carefully.
  - `PhysicalDeviceGroup` stores raw pointers to `PhysicalDevice`; correctness depends on stable object lifetime in `TestICD`.
- **Study notes**:
  - Read this file before `test_icd.cpp`; it defines almost every behavior switch used by dispatch paths.
  - Track defaults (`BUILDER_VALUE_WITH_DEFAULT`) since many tests rely on implicit baseline behavior.

