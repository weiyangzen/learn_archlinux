# Research: sources/gaming/dxvk-nvapi/src/interfaces/vkd3d-proton_interfaces.h

Source group: `group-017777-53a025b9ac67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk-nvapi/src/interfaces/dxvk_interfaces.h`

- **Purpose**
  - Defines COM-style interop contracts between D3D11/DXGI-facing code and DXVK Vulkan internals.
  - Exposes optional Vulkan-backed features (multi-draw, depth bounds, barrier control, NVX CUDA/cubin paths, HDR state control).

- **Important symbols / configuration**
  - Enums:
    - `D3D11_VK_EXTENSION` feature IDs used by `GetExtensionSupport`.
    - `D3D11_VK_BARRIER_CONTROL` currently defines `IGNORE_WRITE_AFTER_WRITE`.
  - Core interfaces:
    - `IDXGIVkInteropFactory`, `IDXGIVkInteropAdapter` for Vulkan instance/physical device access.
    - `ID3D11VkExtDevice` + `ID3D11VkExtDevice1` for feature query and NVX resource/shader interop.
    - `ID3D11VkExtContext` + `ID3D11VkExtContext1` for command-time operations (multi-draw/count, depth bounds, cubin launch).
    - `IDXGIVkInteropFactory1` adds global HDR get/set.
  - Build/compiler detail:
    - GCC/Clang warning suppression for non-virtual dtor in COM interfaces.
    - `__CRT_UUID_DECL` block for non-MSVC UUID binding.

- **Dependencies**
  - `../nvapi_private.h` (likely pulls Win32, DXGI/D3D11, Vulkan typedefs/macros including `MIDL_INTERFACE`, `Vk*`, `PFN_vkGetInstanceProcAddr`).
  - COM ABI (`IUnknown`, GUID identity) and D3D11/DXGI object types.

- **Integration role**
  - Acts as ABI boundary that lets NVAPI-compatible consumers discover DXVK-specific capabilities without static Vulkan linkage assumptions.
  - Interface inheritance (`*1`) indicates versioned extension progression while preserving base compatibility.

- **Risks**
  - ABI fragility: signature/packing/calling-convention mismatch breaks binary compatibility.
  - Feature-ID coupling: enum order/values must remain stable for runtime negotiation.
  - Raw handles (`void*`, `uint32_t driver handles`) increase misuse/lifetime risk.
  - Hidden unusual characters in one comment block suggest possible encoding hygiene issues in tooling/diffs.

- **Study notes**
  - Trace all `QueryInterface` call sites for these GUIDs to map actual runtime availability.
  - Verify which `D3D11_VK_EXTENSION` entries are truly implemented vs merely declared.
  - Check HDR API behavior for thread-safety/global-state semantics.

---

## `sources/gaming/dxvk-nvapi/src/interfaces/shared_interfaces.h`

- **Purpose**
  - Defines shared low-latency telemetry/control interface and frame-latency report payload format.

- **Important symbols / configuration**
  - `D3D_LATENCY_RESULTS`:
    - Versioned struct containing up to 64 `D3D_FRAME_REPORT` entries with detailed CPU/driver/OS/GPU timestamps and GPU timing metrics.
    - Reserved padding fields (`rsvd`) imply forward ABI evolution.
  - `ID3DLowLatencyDevice`:
    - Capability query (`SupportsLowLatency`), sleep control (`LatencySleep`, `SetLatencySleepMode`), marker injection (`SetLatencyMarker`), and telemetry retrieval (`GetLatencyInfo`).
  - Non-MSVC UUID declaration for cross-compiler use.

- **Dependencies**
  - `../nvapi_private.h` for base types (`UINT32`, `UINT64`, `BOOL`, `HRESULT`, `IUnknown`, `MIDL_INTERFACE`).
  - COM binary contract requirements.

- **Integration role**
  - Shared, API-agnostic hook point for Reflex-like low-latency control/reporting across graphics backends in this project.

- **Risks**
  - Version/size contract must match producer-consumer expectations exactly.
  - Timestamp domain consistency is critical (mixed clocks can invalidate analysis).
  - Marker type is untyped `uint32_t`, so semantic drift is possible without strict external enum agreement.

- **Study notes**
  - Locate marker type definitions and clock-source documentation to interpret reports correctly.
  - Confirm whether callers must preinitialize `version` and/or buffer size before `GetLatencyInfo`.

---

## `sources/gaming/dxvk-nvapi/src/interfaces/vkd3d-proton_interfaces.h`

- **Purpose**
  - Declares D3D12-side COM interfaces for vkd3d-proton/DXVK Vulkan interop, NVX cubin/CUDA resource interop, AGS/NV shader extension controls, and command queue/list Vulkan bridging.

- **Important symbols / configuration**
  - Enums:
    - `D3D12_VK_EXTENSION` for capability checks (binary import, image handle, low latency 2, optical flow).
    - `D3D12_OUT_OF_BAND_CQ_TYPE` for queue notifications.
    - `D3D12_AGS_EXTENSION` for AGS feature probes.
  - Data structures:
    - `D3D12_CUBIN_DATA_HANDLE` stores Vulkan CUDA module/function + launch block dims.
    - Versioned/parameter structs for cubin creation and CUDA descriptor object retrieval (`..._PARAMS` with `pNext` extensibility).
  - Interface ladder:
    - `ID3D12DeviceExt` through `ID3D12DeviceExt4` progressively add interop/cubin/descriptor/AGS/NV-opcode capabilities.
    - `ID3D12DXVKInteropDevice` + `...1` expose adapter/extensions/features/resource info and command-buffer interop lifecycle.
    - `ID3D12GraphicsCommandListExt` + `...1` launch cubin shaders from command lists.
    - `ID3D12CommandQueueExt` supports out-of-band queue signaling.
  - Non-MSVC UUID declarations ensure COM GUID lookup across toolchains.

- **Dependencies**
  - `../nvapi_private.h` for Vulkan (`Vk*`), D3D12, COM declarations, and fixed-width types.
  - External Vulkan NVX/NV extension type availability (e.g., `VkCuFunctionNVX`, `VkCuModuleNVX`).

- **Integration role**
  - Primary ABI surface for NVIDIA-specific functionality over D3D12-on-Vulkan translation layers.
  - Bridges descriptor/queue/resource concepts between D3D12 objects and Vulkan handles/layout/state for advanced interop workflows.

- **Risks**
  - High ABI sensitivity due to deep inheritance chain and many pointer out-params.
  - Lifetime ownership is implicit for returned handles/resources; misuse can leak or crash.
  - `pNext` extensibility requires strict struct-version discipline to avoid undefined behavior.
  - Feature probing (`GetExtensionSupport`, `Supports*`) must gate every optional path to avoid hard failures on unsupported stacks.

- **Study notes**
  - Map each interface version to concrete provider implementation and minimum runtime version.
  - Audit call sites for consistent capability gating before cubin/CUDA/AGS operations.
  - Validate queue lock/unlock and command-buffer interop pairing rules (`BeginVk...`/`EndVk...`) for threading safety.

