# Research: sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h/chunk-a2f453b5ba7a-00001-of-00002_research.md` |
| 2 | 262144-289499 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h/chunk-a2f453b5ba7a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a2f453b5ba7a-00001-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h` (Chunk 1/2)

### Purpose
Generated OpenVR public ABI header (SteamVR `2.12.14`) defining cross-process data layouts, enums, and interface vtables used by VR apps/drivers/compositor/overlay services. This chunk is the first half of the file and stops mid-`IVRInput`.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build`.
- Core math/pose/data types: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureWithPose/Depth*`.
- Platform ABI controls:
  - `#pragma pack(push, 8)` broadly; Linux/macOS compatibility exceptions with `pack(4)` for legacy structs (`VREvent_t`, `VRControllerState001_t`, `RenderModel_*`).
  - `VR_INTERFACE`, `VR_CALLTYPE` export/callconv macros by platform/compiler.
- Large enum spaces central to runtime protocol:
  - Device/property/event/error universes: `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, `ETrackedPropertyError`, `EVRCompositorError`, etc.
  - Rendering/input/config enums: `ETextureType`, `EVRSubmitFlags`, `EVRApplicationType`, `VROverlayFlags`, skeletal/input enums.
- Interface version pins (string-based contract), e.g.:
  - `IVRSystem_023`, `IVRCompositor_029`, `IVROverlay_028`, `IVRInput` section (partial in this chunk).
- Settings key namespace constants (`k_pch_*`) for SteamVR, drivers, audio, dashboard, input, etc.

### Dependencies
- Direct includes: `<stdint.h>`, optional `<string>` unless `OPENVR_NO_STL`.
- Forward-declared external graphics APIs:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime/tooling coupling hints:
  - Comments requiring manual sync with `openvr_interop.cs.py` and `openvr_api_flat.h.py` when certain unions change.

### Integration role
This header is the ABI backbone for Proton’s `vrclient_x64` OpenVR interop layer: app code queries interface versions, exchanges packed structs/enums, submits textures/poses/events, and interacts with compositor/overlays/input through these vtables.

### Risks / pitfalls
- ABI fragility:
  - Wrong packing/sizeof or call convention breaks IPC/interface calls.
  - Linux/macOS legacy `pack(4)` exceptions are easy to miss.
- Version mismatch:
  - Interface string mismatch (`IVR*_*`) can fail init or silently disable features.
- Deprecated paths still present:
  - Legacy controller APIs coexist with newer `IVRInput`; accidental use may reduce compatibility.
- Resource/threading hazards:
  - Explicit compositor timing and Vulkan queue access require strict call order.
  - Many APIs require paired release calls (`Free*`, `Release*`, texture handle releases).
- Enum/property sprawl:
  - Reserved/vendor ranges and very large enums increase parsing/mapping error risk in bindings.

### Study notes
- Learn in layers:
  1. Coordinate/pose/texture primitives.
  2. `IVRSystem` lifecycle + tracking + property/event polling.
  3. `IVRCompositor` frame loop (`WaitGetPoses` → submit flow).
  4. Overlays/render models/settings/input.
- Treat this header as protocol spec, not implementation.
- Because this is chunk 1/2, validate remaining `IVRInput` and later interfaces in chunk 2 before final conclusions on full API surface.

### Chunk 2: `chunk-a2f453b5ba7a-00002-of-00002`

### `sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h` (chunk `00002/00002`)

**Purpose**
- Defines late-header OpenVR client interfaces and inline access layer for runtime binding.
- Exposes API surfaces for input binding introspection, shared IO buffers, spatial anchors, debug/profiler hooks, and IPC-managed Vulkan/Linux dmabuf resources.
- Implements the module-global context (`COpenVRContext`) used by convenience getters like `VRSystem()`, `VRInput()`, etc.

**Important symbols / configuration**
- Interface version strings gate ABI compatibility:
  - `IVRInput_Version = "IVRInput_010"`
  - `IVRIOBuffer_Version = "IVRIOBuffer_002"`
  - `IVRSpatialAnchors_Version = "IVRSpatialAnchors_001"`
  - `IVRDebug_Version = "IVRDebug_001"`
  - `IVRIPCResourceManagerClient_Version = "IVRIPCResourceManagerClient_002"`
- Lifecycle/runtime entry points:
  - `VR_Init(...)`, `VR_Shutdown()`, `VR_GetGenericInterface(...)`, `VR_IsInterfaceVersionValid(...)`, `VR_GetInitToken()`.
- Context cache mechanics:
  - `VRToken()` + `CheckClear()` invalidates cached interface pointers when init token changes.
  - `Clear()` nulls all cached interface pointers.
- Notable API groups in this chunk:
  - `IVRInput`: origin naming/info, binding UI/variant helpers.
  - `IVRIOBuffer`: open/read/write/shared property container.
  - `IVRSpatialAnchors`: descriptor/pose creation and query.
  - `IVRDebug`: profiler events + `DriverDebugRequest`.
  - `IVRIPCResourceManagerClient`: shared Vulkan images/buffers/semaphores; Linux dmabuf import/modifier queries; fd handoff.

**Dependencies**
- Heavy cross-type dependency on earlier OpenVR declarations: `EVR*` enums, `TrackedDeviceIndex_t`, `VRAction*Handle_t`, `PropertyContainerHandle_t`, `SharedTextureHandle_t`, `DmabufAttributes_t`, `HmdMatrix34_t`, `RenderModel_ComponentState_t`, etc.
- Platform-conditioned behavior is documented in methods (Linux-only dmabuf/fd paths), though no compile-time guards are shown in this slice.

**Integration role**
- This section is the consumer-facing glue that maps stable version strings to concrete runtime interfaces at startup.
- Proton/vrclient consumers likely call `VR_Init` once, then use inline convenience functions for subsystem access instead of manual `VR_GetGenericInterface` calls.
- Acts as the ABI boundary for driver/runtime interaction without static linkage to concrete implementations.

**Risks / sharp edges**
- Pointer cache correctness relies on token changes; stale pointers are possible if runtime state changes without token update.
- Error handling is caller-driven: many getters fetch interface pointers without propagating `EVRInitError` beyond local checks.
- `OpenVRInternal_ModuleContext()` uses raw storage with a cast (“bypass zero-init constructor” comment); safe only if layout/assumptions remain intact.
- Linux dmabuf IPC APIs involve ownership rules (`dup`, caller closes fd); easy source of leaks or double-close bugs.
- ABI fragility if interface version strings mismatch runtime.

**Study notes**
- Trace expected init flow: `VR_InitInternal2` → token set → context clear → `IVRSystem` version validation → cached accessors.
- Build a quick map of each interface’s ownership/error model before usage (especially `IVRIOBuffer` and IPC resource manager).
- For portability analysis, isolate Linux-only resource-sharing methods and compare fallback paths on non-Linux targets.
