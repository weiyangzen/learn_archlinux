# Research: sources/gaming/dxvk-nvapi/tests/nvapi_sysinfo_nvml.cpp

Source group: `group-017782-b1bf8e0feb28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/tests/meson.build`
- **Purpose:** Defines two test executables: `nvapi...-tests` and `nvofapi...-tests`, including production sources plus test sources.
- **Important symbols/configuration:** `nvapi_src`, `nvapi_tests_src`, `nvofapi_src`, `nvofapi_tests_src`, `target_name`, `cpp_args` sets `DXVK_NVAPI_TARGET_NAME`.
- **Dependencies:** D3D/DXGI libs for NVAPI tests (`lib_dxgi`, `lib_d3d11`, `lib_d3d12`), version lib, include dirs for NVAPI/Vulkan/DX/NVML/Catch2/Trompeloeil.
- **Integration role:** Ensures tests are linked against near-real implementation units (not only mocks), so behavior checks exercise full adapter/resource/capability paths.
- **Risks:** Source lists are manual and long; drift risk when new source files are added but not included here.
- **Study notes:** Build file shows test scope boundaries clearly: NVAPI suite is broad; NVOFAPI suite is narrower.

### `sources/gaming/dxvk-nvapi/tests/nvapi_d3d.cpp`
- **Purpose:** Unit-tests generic D3D-facing NVAPI entry points and Reflex/low-latency behavior.
- **Important symbols/configuration:** `NvAPI_D3D_*` methods, `NV_GET_CURRENT_SLI_STATE_V1/V2`, Reflex structs (`NV_SET_SLEEP_MODE_PARAMS`, `NV_LATENCY_MARKER_PARAMS`, `NV_LATENCY_RESULT_PARAMS`), marker enums, version guards.
- **Dependencies:** Trompeloeil COM mocks (`UnknownMock`, `D3D11DxvkDeviceMock`, `D3DLowLatencyDeviceMock`), `DefaultTestEnvironment`, `NvAPI_Initialize`.
- **Integration role:** Validates glue from opaque `IUnknown*` into concrete D3D9/D3D11/device-context/low-latency interfaces; verifies status-code contract and frame-ID translation logic.
- **Risks:** Heavy reliance on COM `QueryInterface` behavior and reinterpret casts; frame-ID remap logic is complex and can regress silently without these tests.
- **Study notes:** Repeated “current struct version must not be incompatible” tests are intentional forward-compat sentinels.

### `sources/gaming/dxvk-nvapi/tests/nvapi_d3d11.cpp`
- **Purpose:** Tests D3D11-specific NVAPI paths, especially DXVK extension-backed features and failure fallback behavior.
- **Important symbols/configuration:** `ID3D11VkExtDevice(1)`, `ID3D11VkExtContext(1)`, extension probes (`D3D11_VK_EXT_*`), CuBIN APIs, resource-handle/GPU-VA APIs, MultiGPU API.
- **Dependencies:** D3D11 mocks, Trompeloeil expectations/forbids, `DefaultTestEnvironment` for MultiGPU.
- **Integration role:** Confirms NVAPI returns `NVAPI_NO_IMPLEMENTATION` when DXVK extension/interface support is absent, and calls correct DXVK extension methods when present.
- **Risks:** Cache/refcount correctness is subtle (device/context reuse); tests depend on assumption that `NVDX_OBJECT_NONE` maps to `NULL`.
- **Study notes:** Good map of feature gating order: interface availability, extension support, then actual call.

### `sources/gaming/dxvk-nvapi/tests/nvapi_d3d12.cpp`
- **Purpose:** Large coverage of D3D12 NVAPI behavior: shader extension slots, CuBIN/CuBIN64, graphics caps, raytracing extension structs, Reflex async markers.
- **Important symbols/configuration:** `ID3D12DeviceExt/Ext2/Ext4`, `ID3D12GraphicsCommandListExt/Ext1`, `NVAPI_D3D12_*` raytracing EX structs/params, custom R520 geometry struct compatibility, `DXVK_NVAPI_D3D12_NV_SHADER_EXTN` assumption.
- **Dependencies:** D3D12 mocks, `DefaultTestEnvironment`, Vulkan-property mocking via `VkMock`, environment variables (e.g., `DXVK_NVAPI_ALLOW_OTHER_DRIVERS`).
- **Integration role:** Exercises translation layer between NVAPI D3D12 contracts and VKD3D-Proton extension interfaces, including struct-version compatibility and geometry conversion.
- **Risks:** Very high compatibility surface; version/stride/pointer-array conversions are error-prone; behavior differs by compiler path (`_MSC_VER`) and extension availability.
- **Study notes:** The R520 stride tests are key for binary compatibility across NVAPI header evolution.

### `sources/gaming/dxvk-nvapi/tests/nvapi_drs.cpp`
- **Purpose:** Tests DRS (driver settings/profile/application) API behavior, mostly stubbed/limited implementation plus env-driven settings.
- **Important symbols/configuration:** `NvAPI_DRS_*`, `NVDRS_*` version checks, env vars `DXVK_NVAPI_DRS_SETTINGS`, `DXVK_NVAPI_DRS_NGX_*`.
- **Dependencies:** `NvApiDriverSettings.h`, Catch generators, environment-variable parsing behavior.
- **Integration role:** Verifies expected status codes for unsupported mutating operations and validates read-path mapping from env overrides to DRS setting IDs.
- **Risks:** Settings cache initialized on first call; test ordering/global env contamination can hide issues.
- **Study notes:** Useful reference for how NGX-related overrides are exposed through DRS IDs.

### `sources/gaming/dxvk-nvapi/tests/nvapi_main.cpp`
- **Purpose:** Catch2 test entrypoint and tag-alias registration.
- **Important symbols/configuration:** `CATCH_CONFIG_MAIN`, aliases `[@unit-tests]`, `[@system]`, `[@all]`, `CATCH_REGISTER_LISTENER(SectionListener)`.
- **Dependencies:** Catch2 and custom `SectionListener`.
- **Integration role:** Centralizes suite selection and enables listener-driven setup (used by several tests that rely on section-scoped behavior/env).
- **Risks:** Alias definitions must stay aligned with actual tag taxonomy.
- **Study notes:** Fast way to see suite partitioning.

### `sources/gaming/dxvk-nvapi/tests/nvapi_ngx.cpp`
- **Purpose:** Tests NVAPI NGX control/query APIs for override-state and feature support querying.
- **Important symbols/configuration:** `NvAPI_NGX_GetNGXOverrideState`, `NvAPI_NGX_SetNGXOverrideState`, `NvAPI_NGX_GetDriverFeatureSupport`, `NVAPI_MAX_NGX_FEATURES_PER_QUERY`, version checks.
- **Dependencies:** NVAPI NGX structs/enums and status-code semantics.
- **Integration role:** Confirms baseline NGX behavior exposed by dxvk-nvapi wrapper, including validation paths.
- **Risks:** Limited scope; only small subset of NGX feature IDs exercised.
- **Study notes:** Clear template for adding future NGX feature-support table tests.

### `sources/gaming/dxvk-nvapi/tests/nvapi_sysinfo.cpp`
- **Purpose:** Broad sysinfo and GPU identity/capability tests: init/unload, driver version parsing, adapter/GPU metadata, memory info, architecture inference, topology basics.
- **Important symbols/configuration:** `DefaultTestEnvironment`, many `NvAPI_SYS_*`/`NvAPI_GPU_*` APIs, env toggles (`DXVK_ENABLE_NVAPI`, `DXVK_NVAPI_ALLOW_OTHER_DRIVERS`, `DXVK_NVAPI_DRIVER_VERSION`), extensive struct-version sentinels.
- **Dependencies:** DXGI adapter/output mocks, Vulkan property/extension mocks, Catch generators/matchers.
- **Integration role:** Acts as primary conformance harness for how NVAPI metadata is synthesized from DXGI + Vulkan properties.
- **Risks:** Heuristic mappings (driver version decode, architecture and core inference) can be brittle as new drivers/IDs/extensions appear.
- **Study notes:** This file captures most policy decisions for non-NVIDIA fallback and spoofing behavior.

### `sources/gaming/dxvk-nvapi/tests/nvapi_sysinfo_hdr.cpp`
- **Purpose:** Validates HDR capability reporting and HDR color control mapping through DXGI interop.
- **Important symbols/configuration:** `NvAPI_Disp_GetHdrCapabilities`, `NvAPI_Disp_HdrColorControl`, `NV_HDR_CAPABILITIES_V1/V2/V3`, `NV_HDR_COLOR_DATA_VER1/VER2`, `IDXGIVkInteropFactory1`, `GetGlobalHDRState`/`SetGlobalHDRState`.
- **Dependencies:** DXGI output/factory mocks, HDR metadata structures.
- **Integration role:** Ensures NVAPI HDR contracts correctly translate to and from DXGI HDR color space/metadata.
- **Risks:** Behavior differs when interop is missing or global-state query fails; fallback defaults must stay consistent.
- **Study notes:** Good reference for expected coordinate/luminance scaling and mode mapping semantics.

### `sources/gaming/dxvk-nvapi/tests/nvapi_sysinfo_nvml.cpp`
- **Purpose:** Tests NVML-backed sysinfo paths for thermals, clocks, PCIe, fan, P-state, memory adjustments, and graceful degradation.
- **Important symbols/configuration:** NVML availability matrix (`IsAvailable`, handle found/not found), fallback APIs (`DeviceGetUtilizationRates`, `DeviceGetTemperatureV`), NVAPI result mapping (`NO_IMPLEMENTATION`, `HANDLE_INVALIDATED`).
- **Dependencies:** `DefaultTestEnvironment` NVML mock plus DXGI/Vulkan baseline.
- **Integration role:** Validates optional NVML integration layer and fallback behavior when NVML is absent or partially supported.
- **Risks:** Multi-API fallback chains are easy to regress; unit conversions (KB/MB/Hz temp signedness) are sensitive.
- **Study notes:** Provides a complete behavior matrix for “NVML present”, “not present”, and “present but no matching device.”

### `sources/gaming/dxvk-nvapi/tests/nvapi_sysinfo_topo.cpp`
- **Purpose:** Tests topology and handle-enumeration APIs with multi-GPU/multi-display fixture.
- **Important symbols/configuration:** `ExtendedTestEnvironment`, `NvAPI_Enum*` handle APIs, logical/physical/display mapping APIs, display ID queries, connected display ID structs/versioning.
- **Dependencies:** Extended fixture that models two GPUs and three outputs.
- **Integration role:** Verifies consistency and reversibility of handle translation across logical GPU, physical GPU, display handle, and display ID domains.
- **Risks:** Handle identity assumptions (reinterpret-based relations) can break if internal handle model changes.
- **Study notes:** Best entry point for understanding expected topology semantics and enumeration boundaries (`NVAPI_END_ENUMERATION`, buffer sizing behavior).

