# Research: sources/gaming/dxvk/src/d3d11/d3d11_input_layout.cpp

Source group: `group-017799-2646cd8a623a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_device.cpp`
- **Purpose:** Core D3D11 device implementation over DXVK/Vulkan; owns resource creation, shader/module creation, feature/format queries, shared-resource import, and interface multiplexing (`ID3D11Device*`, DXGI device, Vulkan interop, NV extensions, video/reflex helpers).
- **Important symbols/configuration:** `D3D11Device`, `D3D11DXGIDevice`, `D3D11DeviceExt`, `D3D11VideoDevice`, `D3D11ReflexDevice`, `DXGIVkSwapChainFactory`, `DXGIDXVKDevice`; helpers like `Create*Base`, `CreateShaderModule`, `ComputeShaderKey`, `GetFormatSupportFlags`, `GetViewPlaneIndex`, `ConvertRuntimeDescriptor`; config/feature gates via `m_d3d11Options`, `m_deviceFeatures`, `m_shaderOptions`.
- **Dependencies:** Heavy use of DXBC parser/container/signature, D3D11 object classes (buffer/texture/view/state/shader/query/fence), DXVK device/adapter/context/format limits, Win32 D3DKMT shared-handle APIs, Vulkan feature/property queries.
- **Integration role:** Central translation boundary from D3D11 API calls to DXVK resource/shader/state objects and command submissions; also exposes optional paths (NVX CUDA interop, Reflex, Vulkan-handle interop, D3D11on12 passthrough).
- **Risks:** Large behavioral surface with many “compatibility stubs/leniencies” (e.g., RTV-on-buffer returns `S_OK` for game compatibility, many `E_NOTIMPL`/stub interfaces); complex shared-resource import paths (KMT vs NT, D3D9/11 runtime descriptor conversion) are fragile; subtle data-copy correctness risk in `WriteToSubresource` passing `SrcRowPitch` twice into `CopySubresourceData` (depth pitch likely intended).
- **Study notes:** Track call chains `Create*` -> normalize/validate -> object ctor -> `D3D11Initializer`; inspect `CheckResourceViewCompatibility` behavior in related files; validate shader feature gating against `d3d11_features.*`; audit shared-resource fallbacks and keyed mutex/fence synchronization assumptions.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_device.h`
- **Purpose:** Declares the full D3D11/DXGI device stack and companion interfaces/classes.
- **Important symbols/configuration:** Class members define architecture: `D3D11Device` owns initializer/context/state/shader caches and device feature snapshot; `D3D11DXGIDevice` composes all exported interface objects; constants like `InitCommandThreshold`, `DefaultFrameLatency`.
- **Dependencies:** D3D10 compatibility layer, DXGI interface wrappers, DXVK command system, feature/options/state/shader modules, on12/interop/video/reflex helpers.
- **Integration role:** Contract for all methods implemented in `d3d11_device.cpp`; also documents composition boundaries (who owns what).
- **Risks:** Huge interface surface increases regression risk when feature-level/config state mutates at runtime (`CreateDeviceContextState` can update `m_featureLevel` + `m_deviceFeatures`).
- **Study notes:** Use this header as map of subsystems; cross-reference private helpers before touching resource creation or feature checks.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_device_child.h`
- **Purpose:** Generic base templates for D3D11 device-owned COM objects (private data, device back-reference, lifetime rules).
- **Important symbols/configuration:** `D3D11DeviceObject`, `D3D11DeviceChild`, `D3D11StateObject`; custom refcount protocol in `D3D11StateObject` (`m_refPrivate` split counters) to coordinate cache-managed state object destruction.
- **Dependencies:** `ComObject`, `ComPrivateData`, `D3D11StateObjectSet`.
- **Integration role:** Shared foundation used across buffers/textures/views/states/etc.; enforces parent device ref-hold semantics and debug-name propagation.
- **Risks:** Concurrency-sensitive atomic protocol in `D3D11StateObject::ReleasePrivate`; correctness depends on strict coupling with `D3D11StateObjectSet::Destroy`.
- **Study notes:** If debugging leaks/UAF in state caches, start with `AddRefPrivate/ReleasePrivate` and `IsCurrent(version)` flow.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_enums.cpp`
- **Purpose:** Stream output formatter for `D3D_FEATURE_LEVEL`.
- **Important symbols/configuration:** `operator<<(std::ostream&, D3D_FEATURE_LEVEL)`.
- **Dependencies:** `ENUM_NAME`/`ENUM_DEFAULT` macro definitions from project enum utilities.
- **Integration role:** Diagnostic/logging readability.
- **Risks:** Minimal; only stale enum coverage risk if new feature levels are added.
- **Study notes:** Low-priority utility file.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_enums.h`
- **Purpose:** Declares enum stream operator.
- **Important symbols/configuration:** `operator<<` declaration.
- **Dependencies:** `d3d11_include.h`, `<ostream>`.
- **Integration role:** Shared include for logging/diagnostics.
- **Risks:** None significant.
- **Study notes:** Trivial pairing with `.cpp`.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_features.cpp`
- **Purpose:** Builds D3D11 feature-report structs from Vulkan feature/property support and config policy.
- **Important symbols/configuration:** `D3D11DeviceFeatures` ctor; `GetFeatureData`; tier calculators `DetermineConservativeRasterizationTier`, `DetermineSharedResourceTier`, `DetermineTiledResourcesTier`, `DetermineUavExtendedTypedLoadSupport`; `GetMaxFeatureLevel`.
- **Dependencies:** `DxvkDevice` features/properties/adapter limits, `D3D11Options`, Vulkan external memory and sparse/tier capabilities.
- **Integration role:** Canonical source for `CheckFeatureSupport` responses and feature gating in device/shader/resource creation.
- **Risks:** Intentional “lie for compatibility” behavior (e.g., shared-resource tier reporting even without full support) can diverge from real capability; tier computations are policy-heavy and sensitive to driver feature reporting.
- **Study notes:** Critical for app compatibility debugging; compare reported tiers with runtime failures in `d3d11_device.cpp`.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_features.h`
- **Purpose:** Declares feature snapshot container and query API.
- **Important symbols/configuration:** Stored `D3D11_FEATURE_DATA_*` structs; getters for tiled/conservative tiers; `GetTypedFeatureData` size-check helper.
- **Dependencies:** D3D11 feature structs/types, DXVK device types.
- **Integration role:** Stable feature interface consumed by device implementation.
- **Risks:** Struct-size strictness (`Size != sizeof(T)`) can break callers expecting looser behavior.
- **Study notes:** Good anchor for understanding which D3D11 feature queries are implemented.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_fence.cpp`
- **Purpose:** Implements `ID3D11Fence` on top of `DxvkFence`, including shared-handle export and completion waits.
- **Important symbols/configuration:** `D3D11Fence` ctor maps `D3D11_FENCE_FLAG_SHARED` to Vulkan external semaphore type; `CreateSharedHandle`, `SetEventOnCompletion`, `GetCompletedValue`, destruction notifier QI path.
- **Dependencies:** DXVK fence abstraction, Win32/D3DKMT share-object calls, legacy Proton fallback behavior.
- **Integration role:** Synchronization primitive for D3D11.3+ fence API and cross-process/device sharing.
- **Risks:** Partial flag support (`SHARED` only) and fallback path limitations (security attrs/access/name partially ignored).
- **Study notes:** For interop issues, inspect local KMT handle vs legacy shared handle behavior first.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_fence.h`
- **Purpose:** Fence class declaration.
- **Important symbols/configuration:** `m_fence`, `m_flags`, `GetFence()` accessor.
- **Dependencies:** `D3D11DeviceChild`, DXVK fence/query headers.
- **Integration role:** Interface contract for fence creation in device.
- **Risks:** Minimal, mostly structural.
- **Study notes:** Pair with ctor/share-handle semantics in `.cpp`.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_gdi.cpp`
- **Purpose:** GDI interop surface for `IDXGISurface1::GetDC/ReleaseDC`-style workflows using CPU shadow memory and staging readback.
- **Important symbols/configuration:** `D3D11GDISurface::Acquire/Release`, `CreateReadbackResource`, D3DKMT DC-from-memory usage.
- **Dependencies:** D3D11 immediate context copy/map/update APIs, common texture metadata, Win32 GDI + D3DKMT helpers.
- **Integration role:** Bridges legacy GDI rendering path into D3D11 texture subresources.
- **Risks:** CPU copy path can be expensive; only texture1D/2D staging handled; correctness depends on pitch/dirty-rect math.
- **Study notes:** Useful when debugging desktop/UI overlays or apps relying on GDI-compatible textures.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_gdi.h`
- **Purpose:** Declares GDI surface helper object.
- **Important symbols/configuration:** resource/subresource tracking, shadow buffer (`m_data`), acquired-state guard.
- **Dependencies:** Win32 types + D3D11 resource types.
- **Integration role:** Small utility object likely owned by texture/surface interop layer.
- **Risks:** Manual lifecycle with raw `ID3D11Resource*` and GDI handles; misuse can leak or double-release externally.
- **Study notes:** Check call sites for acquire/release pairing guarantees.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_include.h`
- **Purpose:** Central include shim for D3D11 headers after DXGI include setup.
- **Important symbols/configuration:** includes `dxgi_include.h` then `<d3d11_4.h>`.
- **Dependencies:** Build environment’s D3D11 SDK headers.
- **Integration role:** Standardizes include order across D3D11 subsystem.
- **Risks:** None.
- **Study notes:** Reference point for API-level availability assumptions (`ID3D11Device5`, etc.).

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_initializer.cpp`
- **Purpose:** Dedicated resource/shader initialization pipeline with staging-buffer uploads, CS chunk batching, throttling, and shared-resource sync guarantees.
- **Important symbols/configuration:** `InitBuffer/InitTexture/InitUavCounter/InitShaderIcb`; host-visible vs device-local vs tiled paths; thresholds `MaxCommandsPerSubmission`, `MaxMemoryPerSubmission`, `MaxMemoryInFlight`; `SyncSharedTexture`.
- **Dependencies:** `DxvkStagingBuffer`, `sync::Fence`, immediate-context CS injection, texture/buffer layout utilities.
- **Integration role:** Called from device creation paths to enforce deterministic initial contents and avoid app-visible uninitialized data/races.
- **Risks:** Performance-sensitive locking/chunking; memory-pressure stalls; correctness depends on precise subresource packing and flush ordering.
- **Study notes:** Primary file for startup/upload performance tuning and shared-texture race debugging.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_initializer.h`
- **Purpose:** Initializer class API/limits declaration.
- **Important symbols/configuration:** staging sizes and submission/memory thresholds; `EmitCs` chunk push/flush behavior.
- **Dependencies:** DXVK staging + D3D11 resource/view/shader types.
- **Integration role:** Defines initialization orchestration contract consumed by `D3D11Device`.
- **Risks:** Threshold constants are policy knobs with perf/latency tradeoffs.
- **Study notes:** Tune these constants only with profiling across 32-bit/64-bit cases.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_input_layout.cpp`
- **Purpose:** Implements `ID3D11InputLayout` object and D3D10 compatibility interface for vertex input definitions.
- **Important symbols/configuration:** constructor packs attributes+bindings into `m_inputs`; `Compare` does batched `memcmp`; QI exposes `ID3D10InputLayout` and destruction notifier.
- **Dependencies:** `D3D11DeviceChild`, D3D10 wrapper class, DXVK vertex input structs.
- **Integration role:** Materialized by `D3D11Device::CreateInputLayout` after DXBC signature matching.
- **Risks:** `Compare` assumes stable binary representation and compares in groups of 4 entries; safe in current zero-initialized fixed array design but brittle to struct/layout changes.
- **Study notes:** Pair with `CreateInputLayout` logic in device for semantic matching and binding extent computation.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_input_layout.h`
- **Purpose:** Input layout class declaration.
- **Important symbols/configuration:** getters for counts/inputs, `Compare`, D3D10 iface bridge (`m_d3d10`), fixed-size `m_inputs`.
- **Dependencies:** `d3d11_device_child.h`, D3D10 input-layout adapter.
- **Integration role:** Shared contract between device creation and pipeline binding paths.
- **Risks:** Fixed-array limits must match max attribute/binding constants.
- **Study notes:** Verify max constants if extending IA capabilities.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_interfaces.h`
- **Purpose:** Defines DXVK-specific D3D11 extension interfaces and enums (VkExt device/context, NVX CUDA interop hooks, Reflex interface/data structs).
- **Important symbols/configuration:** `D3D11_VK_EXTENSION`, `D3D11_VK_BARRIER_CONTROL`, `ID3D11VkExtDevice[1]`, `ID3D11VkExtContext[1]`, `ID3DLowLatencyDevice`, `D3D_LOW_LATENCY_*` structs, UUID declarations.
- **Dependencies:** DXGI interface declarations, D3D11 types.
- **Integration role:** ABI contract consumed by external apps/tools for non-standard features.
- **Risks:** ABI stability is critical; behavior behind interfaces is partially feature/driver gated.
- **Study notes:** Treat as public contract; changes require compatibility review.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_interop.cpp`
- **Purpose:** Implements `IDXGIVkInteropDevice1` bridge for exposing Vulkan handles/queues, explicit layout transitions, queue lock/unlock, and wrapping external `VkImage` into `ID3D11Texture2D`.
- **Important symbols/configuration:** `GetVulkanHandles`, `GetSubmissionQueue[1]`, `TransitionSurfaceLayout`, `FlushRenderingCommands`, `CreateTexture2DFromVkImage`.
- **Dependencies:** DXVK device/adapter/instance/context, common texture normalization.
- **Integration role:** Interop seam for apps mixing D3D11 and Vulkan ownership/control.
- **Risks:** Caller must obey synchronization/layout ownership rules; invalid desc/image pairing in `CreateTexture2DFromVkImage` can cause hard failures.
- **Study notes:** For interop bugs, inspect queue ownership and explicit flush/transition ordering first.

## FILE: `sources/gaming/dxvk/src/d3d11/d3d11_interop.h`
- **Purpose:** Declares Vulkan interop device class.
- **Important symbols/configuration:** holds container/device pointers; mirrors all interop entrypoints from `.cpp`.
- **Dependencies:** DXGI interop interface definitions, D3D11 include.
- **Integration role:** Header contract for `D3D11DXGIDevice` composition and QI exposure.
- **Risks:** Minimal beyond API misuse by callers.
- **Study notes:** Cross-check against `d3d11_device.cpp` QI routing (`IDXGIVkInteropDevice*`).

