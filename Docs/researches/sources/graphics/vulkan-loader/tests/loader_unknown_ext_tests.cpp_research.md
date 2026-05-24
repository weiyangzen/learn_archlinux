# Research: sources/graphics/vulkan-loader/tests/loader_unknown_ext_tests.cpp

Source group: `group-021936-c68728af7f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/tests/loader_unknown_ext_tests.cpp`

**Purpose**
- Exhaustive conformance tests for loader dispatch of *unknown/non-core Vulkan function names* across `VkPhysicalDevice`, `VkDevice`, `VkCommandBuffer`, and `VkQueue`.
- Validates behavior for direct ICD implementation, layer-provided implementation, layer interception (call-down), mixed multi-layer chains, and multi-ICD device routing.

**Important Symbols / Configuration**
- `TestConfig` + `has_flag(...)`: toggles layer implementation/interception modes in generic test harness.
- Function generators:
  - `custom_functions<T>`: baseline driver-side unknown functions.
  - `layer_intercept_functions<T>`: modifies args/results then forwards via layer’s custom dispatch map.
  - `layer_implementation_functions<T>`: layer owns implementation without forwarding.
- Bulk helpers:
  - `add_function_names`, `fill_implementation_functions`, `fill_device_intercept_functions`, `fill_phys_dev_intercept_functions`.
- Validators:
  - `check_custom_functions`, `check_layer_custom_functions`, and “no implementation/interception” variants.
- Advanced chain model:
  - `LayerInterceptData<UniqueType>` static storage to bind `(layer,name)` per templated intercept.
  - `UnknownFunction` + `UnknownFunctionInfo` + `Functions` typemap framework to compose many combinations and verify interception depth semantics.

**Dependencies**
- `test_environment.h` test harness types: `FrameworkEnvironment`, `InstWrapper`, `DeviceWrapper`, `TestLayer`, `PhysicalDevice`, manifest builders, and loader function wrapper.
- `framework/util/dispatchable_handle.h` and Vulkan/GTest macros (`TEST`, `ASSERT_*`, `EXPECT_*`).

**Integration Role**
- High-value regression net for loader’s unknown-function trampoline path and extension-like dynamic symbol behavior.
- Ensures layer chaining is correct for both `vkGetInstanceProcAddr` and `vkGetDeviceProcAddr` retrieval paths and across mixed implicit/explicit layer topologies.

**Risks / Edge Cases**
- Heavy template/meta construction makes failures hard to localize.
- String-based custom dispatch lookup (`name` keys) is fragile to naming drift.
- Large combinatorial loops (`MAX_NUM_UNKNOWN_EXTS`) can mask specific failing subsets unless logs are precise.
- Some checks rely on arithmetic side effects from intercept layers; minor signature/value changes can silently invalidate expected constants.

**Study Notes**
- Start with `unknown_function_test_impl<ParentType, DispatchableHandleType>`; it is the central scenario matrix.
- Then trace `ManyCombinations` to understand interception-stack semantics (`push_layer_implementation` stops deeper forwarding assumptions).
- Physical-device tests differ from device/queue/cmd-buffer paths in registration APIs (`add_custom_physical_device_*` vs `add_custom_device_*`).

---

## `sources/graphics/vulkan-loader/tests/loader_version_tests.cpp`

**Purpose**
- Validates loader/ICD interface-version negotiation and version-gated behavior (interface v2–v7), including Windows adapter-based discovery/sorting paths and direct-driver-loading extension behavior.
- Also checks manifest/API-version validation diagnostics and 1.3 minor-version function exposure.

**Important Symbols / Configuration**
- Interface negotiation tests: `ICDInterfaceVersion2Plus*`, `ICDInterfaceVersion7*`, mixed-ICD tests.
- Windows v6 path: use of `vk_icdEnumerateAdapterPhysicalDevices`, `platform_shim`, `DXGI`/`D3DKMT` adapter injection, `known_driver_list`.
- `MinorVersionUpdate.Version1_3`: injects many Vulkan 1.3 function pointers (`pd.known_device_functions`) and verifies they are loadable/invocable.
- Manifest/variant diagnostics:
  - Non-zero Vulkan variant in app/ICD/layer manifests.
  - Unknown manifest file format version warnings.
  - Manifest vs `vkEnumerateInstanceVersion` mismatch handling.
- Direct driver loading:
  - `DriverInfo`, `CheckDirectDriverLoading(...)`
  - `VkDirectDriverLoadingListLUNARG` inclusive/exclusive modes and validation/error-path logging.

**Dependencies**
- Core harness from `test_environment.h`.
- Debug log assertion infrastructure: `DebugUtilsLogger`, `FillDebugUtilsCreateDetails`.
- Platform-gated Windows shims and structs under `#if defined(WIN32)`.

**Integration Role**
- Protects loader contract boundaries with ICDs and manifests.
- Ensures optional ecosystem features (adapter sorting, direct driver loading) fail safely and log actionable diagnostics.
- Confirms loader behavior across heterogeneous ICD capabilities in one process.

**Risks / Edge Cases**
- Platform-conditional blocks mean Linux/macOS CI won’t cover Windows-specific regressions.
- Several `TODO` tests (`l4_icd4`, etc.) indicate unimplemented spec-matrix coverage.
- In `CheckDirectDriverLoading`, reverse-iteration loops use `for (size_t i = vec.size() - 1; i == 0; i--)`, which is logically wrong (won’t iterate as intended); this is a likely latent test bug/risk area.
- Typo’d path macro `TEST_ICD_PATH_VERSION_7_WIHTOUT_EXPORTS` suggests brittleness in fixture naming consistency.

**Study Notes**
- Read `CheckDirectDriverLoading` first; many `DirectDriverLoading.*` tests are parameterizations of this helper.
- Then review Windows `version_6` tests to understand adapter-luid based enumeration ordering.
- Use `MinorVersionUpdate.Version1_3` as reference for how loader exposes promoted core functions via injected test ICD symbols.

---

## `sources/graphics/vulkan-loader/tests/loader_wsi_tests.cpp`

**Purpose**
- Validates Window System Integration (WSI) behavior across multiple platforms (Win32/XCB/XLIB/Wayland) and extension combinations.
- Confirms loader fallback/emulation paths when ICD WSI entry points are missing, plus swapchain and surfaceless/surface-maintenance feature behavior.

**Important Symbols / Configuration**
- Platform-guarded suites (`VK_USE_PLATFORM_*`) test repeated pattern:
  - no ICD support -> instance extension failure / null proc address,
  - no ICD create support but extension exposed -> loader handles surface creation,
  - full ICD support -> delegated success,
  - mixed ICD support -> global behavior still valid.
- `cur_icd.enable_icd_wsi` and `set_min_icd_interface_version(5)` are key switches.
- `GoogleSurfaceslessQuery`: tests `VK_GOOGLE_surfaceless_query` with `VK_NULL_HANDLE` surface.
- `SwapchainFunctional`: validates swapchain function loading/calls via both GDPA-resolved and GIPA-resolved paths, plus negative cases.
- `EXTSurfaceMaintenance1`: verifies native vs emulated `VK_EXT_surface_maintenance1` capability/present-mode compatibility.
- Multi-platform cross-check (`MultiPlatformGetPhysicalDeviceSurfaceSupportKHR`) ensures surface support depends on platform-specific ICD, not just global availability.

**Dependencies**
- `test_environment.h` harness, helper `create_surface(...)`.
- Extension and surface structs from Vulkan headers.
- Debug utils for missing ICD proc logging in “presentation support” tests.

**Integration Role**
- Critical guardrail for loader behavior in heterogeneous-driver systems where not all ICDs support identical surface backends.
- Verifies extension gating, proc exposure, and correctness of loader-generated emulation values.

**Risks / Edge Cases**
- Coverage is compile-time platform dependent; each backend needs targeted CI.
- Some tests assume deterministic physical-device ordering (often reverse ICD insertion); fragile if loader ordering policy changes.
- `ASSERT_DEATH` usage in swapchain negative path can be environment-sensitive depending on death-test runtime config.

**Study Notes**
- Treat each platform block as the same behavioral template; compare deltas only in platform-specific entry points/types.
- Focus on three high-signal tests: `SwapchainFunctional`, `GoogleSurfaceslessQuery`, and `EXTSurfaceMaintenance1` for loader logic beyond basic create/destroy paths.
- Cross-platform correctness is best understood by pairing single-platform tests with `MultiPlatformGetPhysicalDeviceSurfaceSupportKHR`.

