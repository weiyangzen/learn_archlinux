# Research: sources/gaming/dxvk-nvapi/tests/nvofapi_tests_private.h

Source group: `group-017783-f74b801e1fcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk-nvapi/tests/nvapi_system.cpp`
- **Purpose:** End-to-end system test that loads `nvapi64.dll` dynamically, resolves many NVAPI entrypoints via `nvapi_QueryInterface`, initializes NVAPI, and queries real GPU/display state.
- **Important symbols/configuration:** `PFN_NvAPI_QueryInterface`, `GetNvAPIProcAddress`, `GETNVAPIPROCADDR` macro, format helpers (`ToGpuType`, `ToGpuArchitecture`, `ToFormattedLuid`, `ToFormattedUuid`), env vars `DXVK_ENABLE_NVAPI=1` and `DXVK_NVAPI_ALLOW_OTHER_DRIVERS=1`, plus optional fallback path using `DXVK_NVAPI_FAKE_VKREFLEX` elsewhere.
- **Dependencies:** Windows API (`LoadLibraryA`, `GetProcAddress`, env APIs), Catch2 assertions/matchers, internal `nvapi_interface_table` mapping.
- **Integration role:** Acts as compatibility smoke/inventory test against local NVIDIA stack, validating both required and optional NVAPI functions and struct-version handling patterns.
- **Risks:** Highly environment-dependent (Windows + NVIDIA driver + physical hardware), can be noisy/flaky across driver versions; leaves global env/process state modified; relies on runtime DLL presence.
- **Study notes:** Good reference for correct NVAPI call ordering (`Initialize`/query/unload), display↔GPU mapping flows, and where API behavior differs by driver version (explicit comments on struct versions).

## `sources/gaming/dxvk-nvapi/tests/nvapi_tests_private.h`
- **Purpose:** Shared test precompiled-style include for NVAPI test suite.
- **Important symbols/configuration:** Disables `-Wnon-virtual-dtor` under GCC/Clang; pulls many internal NVAPI/D3D/Vulkan wrapper headers into tests.
- **Dependencies:** Internal source headers (`nvapi_private`, globals, d3d11/d3d12/vulkan low-latency classes), Catch2, trompeloeil.
- **Integration role:** Gives tests access to non-public implementation details and mocks.
- **Risks:** Tight coupling to private headers increases breakage when internals refactor.
- **Study notes:** This header defines the test visibility boundary; if tests fail after refactor, include graph here is first place to check.

## `sources/gaming/dxvk-nvapi/tests/nvapi_vulkan.cpp`
- **Purpose:** Unit tests for NVAPI Vulkan low-latency/Reflex entrypoints and behavior.
- **Important symbols/configuration:** `DefaultTestEnvironment`, `VkMock`/`VkDeviceMock`/`VkQueueMock`, `DXVK_NVAPI_FAKE_VKREFLEX`, many struct version guards (`*_VER1` vs `*_VER`), APIs like `NvAPI_Vulkan_InitLowLatencyDevice`, `Sleep`, `GetLatency`, `SetLatencyMarker`, `NotifyOutOfBandVkQueue`.
- **Dependencies:** Catch2 sections/generators, trompeloeil expectation model, Vulkan function-pointer resolution through mock `GetDeviceProcAddr`.
- **Integration role:** Validates fallback behavior when Vulkan Reflex symbols are absent, state retention on partial failures, and ABI compatibility checks for struct versions.
- **Risks:** Heavy mock scripting can hide real integration issues; version-compat tests intentionally fail when headers advance and implementation lags.
- **Study notes:** Strong executable spec for expected status codes (`NVAPI_OK`, `NVAPI_NO_IMPLEMENTATION`, `NVAPI_NOT_SUPPORTED`, `NVAPI_INCOMPATIBLE_STRUCT_VERSION`) and graceful degradation rules.

## `sources/gaming/dxvk-nvapi/tests/nvofapi_cuda.cpp`
- **Purpose:** Confirms CUDA Optical Flow API create call is unavailable.
- **Important symbols/configuration:** `NvOFAPICreateInstanceCuda` returns `NV_OF_ERR_OF_NOT_AVAILABLE`.
- **Dependencies:** Minimal Catch2/trompeloeil test scaffolding; local dummy function-list struct.
- **Integration role:** Documents explicit non-support path for CUDA OF backend.
- **Risks:** Very narrow coverage; validates only one error path.
- **Study notes:** Serves as a policy assertion test (feature intentionally disabled/unimplemented).

## `sources/gaming/dxvk-nvapi/tests/nvofapi_d3d11.cpp`
- **Purpose:** Confirms D3D11 Optical Flow API create call is unavailable.
- **Important symbols/configuration:** `NvOFAPICreateInstanceD3D11` expected `NV_OF_ERR_OF_NOT_AVAILABLE`.
- **Dependencies:** `NV_OF_D3D11_API_FUNCTION_LIST` type from OF headers.
- **Integration role:** Locks expected behavior for D3D11 backend gating.
- **Risks:** Same as CUDA test: only top-level availability signal is tested.
- **Study notes:** Indicates D3D11 path is intentionally stubbed or disabled in this tree.

## `sources/gaming/dxvk-nvapi/tests/nvofapi_d3d12.cpp`
- **Purpose:** Tests D3D12 Optical Flow entrypoint initialization/version checks and failure cases.
- **Important symbols/configuration:** `NvOFAPICreateInstanceD3D12`, expected version behavior (`0` invalid, `80` accepted), `D3D12Vkd3dDeviceMock`, `ID3D12DXVKInteropDevice1`/`ID3D12Device4`/`ID3D12DeviceExt` QI setup, `GetExtensionSupport(D3D12_VK_NV_OPTICAL_FLOW)`.
- **Dependencies:** D3D12 mocks, Vulkan mocks, global `resourceFactory` injection via `MockFactory`.
- **Integration role:** Verifies D3D12 OF creation bridges through DXVK interop and Vulkan extension availability checks.
- **Risks:** Uses permissive mock allowances; may miss stricter sequencing/cleanup regressions.
- **Study notes:** Encodes key preconditions for D3D12 OF support: Vulkan availability and `VK_NV_optical_flow` support via interop device.

## `sources/gaming/dxvk-nvapi/tests/nvofapi_main.cpp`
- **Purpose:** Catch2 test runner entrypoint for NVOFAPI tests.
- **Important symbols/configuration:** `CATCH_CONFIG_MAIN`, tag aliases `[@unit-tests]` and `[@all]` mapped to `[d3d11],[d3d12],[vk],[cuda]`, `CATCH_REGISTER_LISTENER(SectionListener)`.
- **Dependencies:** Catch2 plus custom `section_listener`.
- **Integration role:** Centralizes test discovery, tag grouping, and listener-based reporting behavior.
- **Risks:** Tag aliases overlap completely; future tag expansion can drift if aliases not updated.
- **Study notes:** Useful for CI selection filters; both aliases currently equivalent.

## `sources/gaming/dxvk-nvapi/tests/nvofapi_tests_private.h`
- **Purpose:** Shared private include for NVOFAPI tests.
- **Important symbols/configuration:** Same diagnostic suppression pattern as NVAPI test header; includes `nvofapi_private`, entrypoints, globals.
- **Dependencies:** Internal NVOF implementation headers, Catch2, trompeloeil.
- **Integration role:** Gives unit tests direct visibility into internal OF API state/entrypoints.
- **Risks:** Internal-header coupling increases refactor sensitivity.
- **Study notes:** Parallel structure to `nvapi_tests_private.h` suggests consistent testing pattern across modules.

## `sources/gaming/dxvk-nvapi/tests/nvofapi_vk.cpp`
- **Purpose:** Tests Vulkan Optical Flow instance creation and failure paths.
- **Important symbols/configuration:** `NvOFAPICreateInstanceVk` version check (`0` invalid, `80` accepted), mocked Vulkan loader methods (`IsAvailable`, `GetInstanceProcAddr`, `GetDeviceProcAddr`), requirement for `VK_NV_optical_flow`.
- **Dependencies:** `MockFactory`, Vulkan mocks, Catch2/trompeloeil.
- **Integration role:** Guards Vulkan OF backend initialization logic and extension probing behavior.
- **Risks:** In provided snippet, one section labels “without VK_NV_optical_flow” while still setting `IsAvailable(false)`; test intent is clear but setup may conflate failure causes.
- **Study notes:** Good place to verify extension detection logic if OF Vulkan regressions appear.

## `sources/gaming/dxvk-nvapi/tests/util.cpp`
- **Purpose:** Broad unit tests for utility subsystems: DRS parsing/env enrichment, log formatting, string helpers, and NVIDIA-style version packing.
- **Important symbols/configuration:** `dxvk::drs::*`, `dxvk::log::fmt::*`, `dxvk::str::*`, `dxvk::nvVersion*`/`nvMakeVersion`; env-driven DRS enrichment via `TEST_` prefix vars.
- **Dependencies:** Internal utility headers (`util_drs`, `util_log`, `util_string`, `util_version`), Catch2 generators/matchers.
- **Integration role:** Provides regression safety for parsing/formatting contracts used across NVAPI/NGX/NVOF paths, including case-insensitive key handling and struct log serialization.
- **Risks:** Some assertions depend on exact string formatting, so benign formatting refactors can break tests; environment variable use can leak across tests if not isolated.
- **Study notes:** High-value reference for accepted input spellings (hex/decimal, symbolic names, case-insensitive keys) and expected canonical output formats.

