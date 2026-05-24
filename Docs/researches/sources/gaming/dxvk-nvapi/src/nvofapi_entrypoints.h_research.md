# Research: sources/gaming/dxvk-nvapi/src/nvofapi_entrypoints.h

Source group: `group-017776-0916f341470a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk-nvapi/src/meson.build`
- **Purpose:** Build script defining two shared libraries: `nvapi(+suffix)` and `nvofapi(+suffix)`.
- **Important symbols/configuration:** `nvapi_src`, `nvofapi_src`, `target_suffix`, `dxvk_cpu_family == 'x86_64'` gate for NVOF build, `-DDXVK_NVAPI_TARGET_NAME`, `.def` export files.
- **Dependencies:** NVAPI links `lib_dxgi/lib_d3d11/lib_d3d12/lib_version`; NVOF links `lib_version`; include dirs for NVAPI/Vulkan/DX/NVML/NVOF headers.
- **Integration role:** Central assembly point wiring all translation units into Windows-compatible DLL names/exports.
- **Risks:** Architecture-gated NVOF may surprise 32-bit consumers; wrong target suffix or `.def` mismatch can break loader expectations.
- **Study notes:** Source lists reveal module boundaries (core NVAPI, D3D11/12, Vulkan, DRS, NGX, SYS, NVOF).

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi.cpp`
- **Purpose:** Core NVAPI lifecycle and generic GPU/display enumeration/query entrypoints.
- **Important symbols/configuration:** `initializationMutex`, `initializationCount`, global `nvapiAdapterRegistry`/`resourceFactory`, `NvAPI_Initialize`/`NvAPI_Unload`.
- **Dependencies:** `nvapi_globals`, adapter/output registry, status/log/string/env utilities, compile-time version/config macros.
- **Integration role:** Bootstraps global state and exposes foundational handles used by many other NVAPI modules.
- **Risks:** Handle model uses `reinterpret_cast` of internal pointers; lifetime correctness depends on init/unload discipline; TCC path hardcoded absent.
- **Study notes:** Many functions follow same template: trace -> init check -> arg/version check -> registry lookup -> fill struct -> status code.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi.def`
- **Purpose:** 32-bit DLL export definition.
- **Important symbols/configuration:** Exports only `nvapi_QueryInterface @2` from `nvapi.dll`.
- **Dependencies:** Must match built target name and dispatcher implementation.
- **Integration role:** Preserves Windows NVAPI ABI contract based on query-interface dispatch.
- **Risks:** Ordinal/name mismatch breaks runtime symbol resolution.
- **Study notes:** Confirms all functional entrypoints are dynamically resolved via one exported dispatcher.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi64.def`
- **Purpose:** 64-bit DLL export definition.
- **Important symbols/configuration:** Exports `nvapi_QueryInterface @2` from `nvapi64.dll`.
- **Dependencies:** Must align with `target_name` and dispatcher symbol.
- **Integration role:** x64 ABI surface equivalent to 32-bit variant.
- **Risks:** Any divergence from expected library name/ordinal impacts app loading.
- **Study notes:** Same one-export pattern as `nvapi.def`.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_d3d.cpp`
- **Purpose:** Common D3D NVAPI bridge functions (resource handles, SLI state, Reflex/latency controls).
- **Important symbols/configuration:** `NvapiD3dLowLatencyDevice`, `env::needsUnsupportedLowLatencyDevice`, many `thread_local alreadyLogged*` throttles.
- **Dependencies:** D3D9/D3D11 QueryInterface checks, swapchain present path, low-latency device wrapper, status/log/env utils.
- **Integration role:** Compatibility shim where unsupported features are stubbed while latency-related features can delegate to backend wrappers.
- **Risks:** Some APIs are fake/stubbed (`NoImplementation`, passthrough handles), which may satisfy probes but not behavior-heavy callers.
- **Study notes:** `NvAPI_D3D_GetCurrentSLIState` intentionally emulates no-SLI; latency marker unsupported types are silently ignored with one-time log.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_d3d11.cpp`
- **Purpose:** D3D11-specific NVAPI entrypoints including advanced compute/resource interop shims.
- **Important symbols/configuration:** `NvapiD3d11Device::GetOrCreate` delegation pattern, version-checked structs, cubin/PTX and resource-handle methods.
- **Dependencies:** Native `D3D11CreateDevice*`, adapter registry for MultiGPU caps, internal D3D11 device wrapper.
- **Integration role:** Front-door API layer translating NVAPI calls into wrapper methods or stubs.
- **Risks:** Broad reliance on wrapper support; many code paths return `E_NOTIMPL`-mapped statuses; API may appear available but partially functional.
- **Study notes:** Uniform implementation pattern makes audit easy: validate inputs/version -> wrapper dispatch -> map HRESULT to NVAPI status.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_d3d12.cpp`
- **Purpose:** D3D12 NVAPI surface: shader extension controls, cubin operations, raytracing helpers, latency/reflex, capability reporting.
- **Important symbols/configuration:** `env::isD3d12NvShaderExtnEnabled`, `Cubin64bitSupportAvailable`, `ConvertBuildRaytracingAccelerationStructureInputs`, SM mapping from architecture IDs.
- **Dependencies:** `NvapiD3d12Device/GraphicsCommandList/CommandQueue`, adapter registry, Vulkan-extension-derived capability hints, status/env utilities.
- **Integration role:** Largest translation layer between NVAPI D3D12 semantics and available DXVK/VKD3D/Vulkan-backed features.
- **Risks:** Capability inference may drift from actual downstream stack; many advanced caps forced to NONE; partial support can confuse capability-sensitive apps.
- **Study notes:** Good file to map feature policy decisions (what is exposed, spoofed, rejected, or passthrough).

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_disp.cpp`
- **Purpose:** Display/HDR control APIs.
- **Important symbols/configuration:** `HDRModeToColorSpace`, `ColorSpaceToHDRMode`, `NvAPI_Disp_GetHdrCapabilities`, `NvAPI_Disp_HdrColorControl`.
- **Dependencies:** Adapter output color data, interop factory for global HDR state, DXGI color space and HDR metadata structs.
- **Integration role:** Bridges NVAPI HDR model to DXGI/Vulkan-interoperable color state.
- **Risks:** Fallback behavior may report or set approximated state; unrecognized modes/colorspaces fallback silently with logs.
- **Study notes:** Versioned struct handling is explicit for V1/V2/V3 capabilities and V1/V2 color data.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_drs.cpp`
- **Purpose:** Driver profile settings (DRS) compatibility layer, mostly read-only/stubbed.
- **Important symbols/configuration:** Fake static session/profile handles, env overrides via `DXVK_NVAPI_DRS_SETTINGS` and `DXVK_NVAPI_DRS_*`, `NvApiDriverSettings.c` maps.
- **Dependencies:** DRS setting maps, env parsing helper (`util_drs`), status/string utils.
- **Integration role:** Lets apps query expected profile/settings interfaces; allows controlled DWORD overrides from environment.
- **Risks:** Non-persistent and mostly `NotSupported` for writes; synthetic handles are constant placeholders; behavior diverges from real NV control panel stack.
- **Study notes:** `NvAPI_DRS_GetSetting` is the key practical path; logs applied overrides once.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_globals.cpp`
- **Purpose:** Defines global NVAPI runtime state storage.
- **Important symbols/configuration:** `initializationCount`, `resourceFactory`, `nvapiAdapterRegistry`.
- **Dependencies:** `nvapi_globals.h` declarations and types.
- **Integration role:** Shared singleton-like state used across NVAPI translation units.
- **Risks:** Global mutable state requires strict lifecycle synchronization.
- **Study notes:** Minimal file; lifecycle control happens in `NvAPI_Initialize/Unload`.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_globals.h`
- **Purpose:** Exposes extern declarations for global NVAPI state.
- **Important symbols/configuration:** externs for init counter, resource factory, adapter registry.
- **Dependencies:** `nvapi_private.h`, resource factory and adapter registry headers.
- **Integration role:** Cross-module state-sharing contract.
- **Risks:** Tight coupling; refactor-sensitive include graph.
- **Study notes:** Useful starting point for tracing who mutates global registry.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_gpu.cpp`
- **Purpose:** GPU property/telemetry APIs (PCI, memory, clocks, thermals, UUID, architecture, CUDA-capable list).
- **Important symbols/configuration:** Heavy NVML-backed paths, `env::needsSucceededGpuQuery`/spoofing hooks, extensive version-struct switches.
- **Dependencies:** Adapter registry, NVML wrapper access from adapter, status/string/env utilities.
- **Integration role:** Core hardware-query facade feeding game/engine checks and feature gating.
- **Risks:** Mixed real/fallback/spoofed values can cause app assumptions mismatch; handle invalidation and partial NVML support paths are complex.
- **Study notes:** Many robust fallbacks exist (older NVML APIs, “succeed without data” modes) to maximize app compatibility.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_interface.cpp`
- **Purpose:** Implements `nvapi_QueryInterface` dispatcher from function ID to function pointer.
- **Important symbols/configuration:** `nvapi_interface_table` lookup, `DXVK_NVAPI_DISABLE_ENTRYPOINTS` filter, cached `registry` map, macro-based method insertion list.
- **Dependencies:** Interface table definition, logging/string utilities, all exported NVAPI symbols linked in TU set.
- **Integration role:** Primary ABI dispatch choke-point; every call path starts here.
- **Risks:** Manual insertion list completeness is critical; missing mapping yields null pointer despite implementation existing.
- **Study notes:** One-time logs distinguish recognized vs unrecognized disabled entrypoint names.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_mosaic.cpp`
- **Purpose:** Stub for Mosaic viewport query.
- **Important symbols/configuration:** `NvAPI_Mosaic_GetDisplayViewportsByResolution` always returns `MosaicNotActive`.
- **Dependencies:** Status/log utilities.
- **Integration role:** Explicitly advertises no Mosaic topology support.
- **Risks:** Apps requiring Mosaic may degrade or refuse advanced display modes.
- **Study notes:** Clear intentional non-support surface.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_ngx.cpp`
- **Purpose:** NGX override/feature-support NVAPI entrypoints.
- **Important symbols/configuration:** Strict version checks; DLSS override get/set stubs; feature support loop with only `SET_FLIP_CONFIG_V2` marked supported.
- **Dependencies:** NVAPI NGX structs/enums via headers, status/log utilities.
- **Integration role:** Minimal NGX compatibility responses for callers probing driver-side capabilities.
- **Risks:** Very limited supported feature IDs may block newer NGX paths.
- **Study notes:** Good candidate for expansion when NGX feature matrix grows.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_private.h`
- **Purpose:** Central umbrella header for common includes, NVAPI includes, and calling-convention macros.
- **Important symbols/configuration:** `NVAPI_QUERY_INTERFACE`, `NVAPI_FUNCTION`, `MAP_ENUM_VALUE`, compiler-specific `_ReturnAddress` handling.
- **Dependencies:** D3D9/DXGI/D3D11/D3D12/Vulkan/NVML/NVAPI headers and standard library.
- **Integration role:** Shared compile-time foundation for nearly all source files.
- **Risks:** Broad include surface can increase compile coupling and platform-fragility.
- **Study notes:** `NVAPI_INTERNAL` and SAL handling indicate compatibility workarounds for upstream NVAPI headers.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_sys.cpp`
- **Purpose:** System-level NVAPI queries (driver branch/version, display->GPU, physical/logical GPU lists).
- **Important symbols/configuration:** Versioned `NV_DISPLAY_DRIVER_INFO` filling, branch string format `r<SDK>_<DXVK_NVAPI_VERSION>`.
- **Dependencies:** Adapter/output registry and version macros.
- **Integration role:** Supplies global driver identity and GPU inventory data often read during startup.
- **Risks:** Some fields are policy-assumed (`DCH`, GameReady flags), not truly detected.
- **Study notes:** Mirrors patterns from `nvapi.cpp` and `nvapi_gpu.cpp` for registry validation and struct-version gating.

## FILE: `sources/gaming/dxvk-nvapi/src/nvapi_vulkan.cpp`
- **Purpose:** Vulkan low-latency/reflex NVAPI bridge.
- **Important symbols/configuration:** `NvapiVulkanLowLatencyDevice` lifecycle and command paths; env toggles like `DXVK_NVAPI_FAKE_VKREFLEX`.
- **Dependencies:** Resource factory global, Vulkan device/queue handles, Vulkan low-latency extension availability.
- **Integration role:** Enables NVAPI-style Reflex/latency APIs for Vulkan applications via layer/device wrappers.
- **Risks:** Layer/extension absence yields fallback/fake-success modes; correctness depends on dispatch-table and loader availability.
- **Study notes:** Distinguishes invalid argument, invalid pointer, and handle-invalidated states carefully for app compatibility.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi.cpp`
- **Purpose:** Common NVOF session/capability entrypoints.
- **Important symbols/configuration:** Handle cast to `NvOFInstance*`, `OFSessionInit/Destroy/GetCaps`, `NvOFGetMaxSupportedApiVersion`.
- **Dependencies:** NVOF instance interface, status/log utilities.
- **Integration role:** Shared core called by D3D12/Vulkan API-function-list implementations.
- **Risks:** `OFSessionGetLastError` unimplemented (`ErrorGeneric`), which may reduce diagnosability for callers.
- **Study notes:** Session lifetime is explicit (`new` in backend create path, `delete` in destroy).

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi64.def`
- **Purpose:** Export definitions for NVOF DLL.
- **Important symbols/configuration:** Exports create-instance funcs for CUDA/D3D11/D3D12/Vk and version query, with ordinals 1-5.
- **Dependencies:** Must match implemented entrypoint symbols.
- **Integration role:** ABI surface for optical-flow API consumer loading.
- **Risks:** Exporting unavailable backends (CUDA/D3D11) that return failure is intentional but can surprise clients.
- **Study notes:** Library name is `nvofapi.dll` even in `64` def context.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_cuda.cpp`
- **Purpose:** CUDA NVOF create-instance stub.
- **Important symbols/configuration:** `NvOFAPICreateInstanceCuda` returns `OFNotAvailable`.
- **Dependencies:** NVOF status/log utilities.
- **Integration role:** Explicitly declines CUDA backend while keeping symbol presence.
- **Risks:** Clients that hard-require CUDA path will fail early.
- **Study notes:** Minimal deliberate non-support.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_d3d11.cpp`
- **Purpose:** D3D11 NVOF create-instance stub.
- **Important symbols/configuration:** `NvOFAPICreateInstanceD3D11` returns `OFNotAvailable`.
- **Dependencies:** NVOF status/log utilities.
- **Integration role:** Preserves ABI entrypoint without implementation.
- **Risks:** D3D11 optical-flow clients unsupported.
- **Study notes:** Similar pattern to CUDA stub.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_d3d12.cpp`
- **Purpose:** D3D12 optical-flow implementation and API-function-list wiring.
- **Important symbols/configuration:** `CreateOpticalFlowD3D12`, register/unregister/execute helpers, API major-version check (`==5`), initialization mutex and shared `resourceFactory`.
- **Dependencies:** `NvOFInstanceD3D12`, `NvOFImage`, shared resource factory, build/version/env logging helpers.
- **Integration role:** Main functional NVOF backend in this set (non-stub).
- **Risks:** Several functions assume valid handles/params with limited defensive checks; failure path often maps to generic error.
- **Study notes:** Entrypoint table fill is explicit; good map for what OF features are exposed to clients.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_entrypoints.h`
- **Purpose:** Declares common NVOF entrypoints shared across backend-specific create-instance flows.
- **Important symbols/configuration:** `OFSession*` declarations and CUDA create-instance signature override using `void*` list.
- **Dependencies:** `nvofapi_private.h`.
- **Integration role:** Header contract used by D3D12/Vulkan NVOF modules.
- **Risks:** Signature drift with implementation would break ETBL wiring.
- **Study notes:** CUDA declaration avoids direct `cuda.h` coupling by design.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_globals.cpp`
- **Purpose:** Defines global NVOF shared `resourceFactory`.
- **Important symbols/configuration:** `std::unique_ptr<dxvk::ResourceFactory> resourceFactory`.
- **Dependencies:** `nvofapi_globals.h`.
- **Integration role:** Shared backend factory across NVOF sessions/backends.
- **Risks:** Global mutable pointer requires init locking (provided in backend files).
- **Study notes:** Mirrors NVAPI globals pattern, but only one global object.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_globals.h`
- **Purpose:** Extern declaration for NVOF global resource factory.
- **Important symbols/configuration:** `extern std::unique_ptr<dxvk::ResourceFactory> resourceFactory`.
- **Dependencies:** `nvofapi_private.h`, `shared/resource_factory.h`.
- **Integration role:** Cross-file shared state declaration.
- **Risks:** Global state coupling.
- **Study notes:** Small but central for backend init flows.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_private.h`
- **Purpose:** NVOF private umbrella header and calling-convention macros.
- **Important symbols/configuration:** Includes NV Optical Flow headers for D3D11/D3D12/Vulkan; defines `NVOFAPI_CREATE_INSTANCE`, `NVOFAPI_FUNCTION`.
- **Dependencies:** Includes `nvapi_private.h` plus NVOF SDK headers.
- **Integration role:** Common compile/runtime ABI definitions for all NVOF modules.
- **Risks:** Inherits large include surface from NVAPI private header.
- **Study notes:** `NVOFAPI` macro use ensures proper NV OF calling convention.

## FILE: `sources/gaming/dxvk-nvapi/src/nvofapi_vk.cpp`
- **Purpose:** Vulkan optical-flow backend and API-function-list wiring.
- **Important symbols/configuration:** `CreateOpticalFlowVk`, `RegisterResourceVk`, `ExecuteVk`, version-major check `==5`.
- **Dependencies:** `NvOFInstanceVk`, `NvOFImage`, shared factory, env/log/status helpers.
- **Integration role:** Functional Vulkan NVOF path, parallel to D3D12 backend.
- **Risks:** `GetSurfaceFormat*Vk` and `UnregisterResourceVk` return generic error despite performing some actions; may indicate incomplete contract behavior.
- **Study notes:** Logs build/client version on instance creation, useful for runtime tracing.

