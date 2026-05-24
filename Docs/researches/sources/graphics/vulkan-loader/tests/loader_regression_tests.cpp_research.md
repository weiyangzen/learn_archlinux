# Research: sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp/chunk-376fc999f933-00001-of-00002_research.md` |
| 2 | 262144-272969 | `Docs/researches/chunks/sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp/chunk-376fc999f933-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-376fc999f933-00001-of-00002`

## CHUNK Notes: [sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp) (bytes 0-262144, partial file)

### Purpose
- Large Vulkan loader regression suite validating loader behavior against fake ICDs/layers across instance/device creation, enumeration APIs, manifest discovery, filtering, sorting, portability handling, WSI/swapchain paths, and platform-specific driver ordering.
- Acts as conformance/compatibility guardrails for loader policy decisions (error normalization, filtering rules, extension/layer visibility, portability gating).

### Important symbols and configuration
- Core fixtures/wrappers:
  - `FrameworkEnvironment`: constructs test world (ICDs, layers, manifests, env vars, registry/shim state, platform behavior).
  - `InstWrapper`, `DeviceWrapper`: helper wrappers around `vkCreateInstance`/`vkCreateDevice` and related calls.
  - `ManifestICD`, `ManifestLayer`, `ManifestOptions`, `PhysicalDevice`, `Extension`: declarative test manifests/device capability setup.
  - `DebugUtilsLogger`, `DebugUtilsWrapper`, `FillDebugUtilsCreateDetails`: captures loader diagnostics.
  - `EnvVarWrapper`: toggles loader env flags inside tests.
- High-use helper functions in this chunk:
  - `exercise_EnumerateDeviceExtensionProperties(...)`: shared stress-pattern checker for extension enumeration semantics.
  - `FillInRandomDeviceProps(...)`: populates fake device properties for sorting/group tests.
  - `try_create_swapchain(...)`, `add_driver_for_unloading_testing(...)`, `add_empty_driver_for_unloading_testing(...)`: WSI/driver-unload regression scaffolding.
  - Windows-only `add_dxgi_adapter(...)`: simulates DXGI/LUID-linked adapter-driver mapping.
- Notable env/config toggles validated:
  - `VK_LOADER_DISABLE_INST_EXT_FILTER`
  - `VK_LOADER_DISABLE_SELECT`
  - device/vendor/driver filtering wrappers (`env_var_vk_loader_device_id_filter`, `...vendor_id_filter`, `...driver_id_filter`)
- Compile-time/platform branches:
  - Linux/BSD/GNU/QNX sorting + symlink discovery tests.
  - Windows registry/app-package/DXGI/LUID behavior.
  - Apple bundle discovery behavior.
- Portability policy strings and checks:
  - `portability_driver_warning`, `portability_flag_missing`, `portability_extension_missing`
  - Interplay of `VK_INSTANCE_CREATE_ENUMERATE_PORTABILITY_BIT_KHR` and `VK_KHR_portability_enumeration`.

### Dependencies
- Local test infra: `manifest_builders.h`, `test_environment.h` (fake ICD/layer runtime + manifest/registry shims).
- GoogleTest (`TEST`, `ASSERT_*`, `EXPECT_*`, `ASSERT_DEATH`).
- Vulkan loader API surface (core + KHR/EXT extensions, debug utils/report, groups, tooling info, WSI/swapchain).
- Platform shims for registry (Windows), filesystem/symlink behavior (Unix), bundle behavior (macOS).

### Integration role
- Serves as a high-coverage regression layer between loader core logic and fake-driver ecosystem.
- Encodes expected loader contracts for:
  - API return codes (`VK_SUCCESS`, `VK_INCOMPLETE`, `VK_ERROR_*` normalization),
  - deterministic ordering/sorting behavior,
  - manifest discovery precedence/dedup/filtering,
  - layer chain safety and corruption detection policies (`LLP_LAYER_21/22` death tests),
  - portability-driver filtering semantics.

### Risks / fragility
- Many assertions depend on strict enumeration order; loader policy changes can trigger widespread expected-value updates.
- Platform-conditional message text assertions are brittle to wording changes.
- Stateful mutation of fake ICD/device/group sets between repeated calls is intentional but can hide subtle fixture-coupling bugs.
- `rand()` use in property filler can reduce reproducibility if future assertions start depending on those random fields.
- Death tests with pointer-format regex are architecture/ABI sensitive.
- This chunk ends mid-test (`DriverUnloadingFromZeroPhysDevs.InMiddleOfList`), so unloading test conclusions are incomplete in this partial view.

### Study notes
- Best read by thematic blocks:
  1. `CreateInstance/CreateDevice` validation and deprecated device-layer handling.
  2. Enumeration contract tests (`Instance/Device extensions`, physical devices, groups).
  3. Dynamic topology mutations (add/remove devices/groups across repeated calls).
  4. Filtering/sorting behavior (env-var-driven, PCI/device/vendor/driver ID).
  5. Manifest loading/discovery/arch mismatch/wrong binary/invalid JSON hardening.
  6. Portability ICD policy and flag/extension gating.
  7. Platform-specific branches (Windows registry/DXGI, macOS bundles, Unix symlinks).
- Cross-reference later chunk for completion of driver-unloading scenarios and any additional regression clusters.

### Chunk 2: `chunk-376fc999f933-00002-of-00002`

### CHUNK Notes: `sources/graphics/vulkan-loader/tests/loader_regression_tests.cpp` (bytes `262144-272969`)

**Purpose**
- This chunk is a regression-test segment focused on Vulkan loader behavior when some or all ICDs report zero physical devices, especially around driver unloading/lifetime edge cases.
- It stress-tests handle creation/destruction paths (`VkDebugUtilsMessengerEXT`, `VkSurfaceKHR`, debug-report callbacks) before and after physical-device enumeration.

**Important symbols and configuration**
- Test group: `TEST(DriverUnloadingFromZeroPhysDevs, ...)` with cases:
1. `AtFrontAndBack`
2. `MultipleEnumerateCalls`
3. `NoPhysicalDevices`
4. `HandleRecreation`
- Environment setup helpers:
  - `add_empty_driver_for_unloading_testing(env)` (ICDs with no physical devices)
  - `add_driver_for_unloading_testing(env)` (ICDs with physical devices)
- Instance setup repeatedly enables WSI plus debug report:
  - `inst.create_info.setup_WSI().add_extension("VK_EXT_debug_report")`
  - `FillDebugUtilsCreateDetails(...)`
- Heavy handle churn:
  - create 35 messengers + 35 surfaces in several tests
  - in `HandleRecreation`, erase alternating items, then add 100 more
- Device path:
  - per physical device, create logical device with `VK_KHR_swapchain`
  - call `try_create_swapchain(...)` for every stored surface
- Negative-path expectation:
  - `inst.GetPhysDevs(VK_ERROR_INITIALIZATION_FAILED)` when all drivers are empty
- Extension enumeration check:
  - expects `extension_count == 6` (“default + surface extensions” in this test harness)
- Debug callback verification:
  - loads `vkSubmitDebugUtilsMessageEXT`, submits `"I'm a test message!"`
  - asserts `log.count(...) == 121` (`120 + 1`)

**Dependencies**
- Vulkan loader test framework wrappers: `FrameworkEnvironment`, `InstWrapper`, `DeviceWrapper`, `DebugUtilsWrapper`, `DebugUtilsLogger`, `WrappedHandle`.
- Vulkan APIs/extensions used in chunk:
  - `VK_EXT_debug_utils`, `VK_EXT_debug_report`, `VK_KHR_swapchain`, surface creation/destroy paths.
- GoogleTest macros: `TEST`, `ASSERT_EQ`, `ASSERT_TRUE`.

**Integration role**
- Validates loader robustness when ICD mix includes empty drivers at different positions and across repeated enumeration calls.
- Exercises global/instance dispatch table stability under large and changing non-dispatchable-handle sets.
- Confirms error semantics and callback plumbing remain valid even after loader/driver churn.

**Risks and fragility**
- Hardcoded `extension_count == 6` can be brittle if harness defaults/platform WSI extension set changes.
- Large handle-count assumptions (`35`, `100`, expected `120`) tightly couple tests to internal bookkeeping behavior.
- These tests can be sensitive to platform-specific surface support and ICD ordering semantics.

**Study notes**
- Compare with earlier chunk/tests in this file for helper implementations (`create_surface`, `try_create_swapchain`, debug log counting semantics).
- Trace why expected debug-message count is exactly `120 + 1`; this likely encodes prior callback fan-out behavior worth documenting.
- If failures appear only on some platforms, first inspect WSI extension exposure and mock ICD ordering.
