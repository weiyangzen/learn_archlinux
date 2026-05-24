# Research: sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h/chunk-2f1c8d1eadb6-00001-of-00002_research.md` |
| 2 | 262144-278792 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h/chunk-2f1c8d1eadb6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2f1c8d1eadb6-00001-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h` (chunk 1/2)

### Purpose
Auto-generated OpenVR C++ API surface for SteamVR **2.5.1**. This chunk defines core ABI types, constants, enums, event payloads, and major interfaces used by VR apps/drivers/runtime IPC boundaries.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 2/5/1`.
- ABI/packing/calls:
  - frequent `#pragma pack(push, 8)` and Linux/macOS compatibility `#pragma pack(push, 4)` blocks.
  - `VR_INTERFACE`, `VR_CALLTYPE` macros for export/calling convention portability.
- Core math/data structs: `HmdMatrix*`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureWithPose/Depth`.
- Large ID enums that act as stable protocol values:
  - `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, `EVROverlayError`, `EVRCompositorError`, etc.
- Event transport:
  - `VREvent_Data_t` union + `VREvent_t` envelope.
- Interface version strings (contract pins), e.g.:
  - `IVRSystem_022`, `IVRCompositor_028`, `IVROverlay_027`, `IVRInput_010`, etc.
- Settings key namespace constants (`k_pch_*`) for SteamVR/OpenXR/drivers/audio/power/dashboard/etc.

### Dependencies
- Standard: `<stdint.h>`, later `<string>`.
- Forward-declared graphics APIs to avoid heavy includes:
  - Vulkan (`Vk*`), D3D12 (`ID3D12Resource`, `ID3D12CommandQueue`).
- Relies on C++ inheritance/virtual interfaces; no implementation here.

### Integration role
Acts as the canonical binary/API contract between:
- client apps (scene, overlay, utility),
- SteamVR runtime/compositor,
- drivers and tools (input, overlays, tracked camera, screenshots, resources, IO buffers, spatial anchors).
In this repo context, it is reference material for Proton/VR client compatibility and interface/version matching.

### Risks and sharp edges
- ABI fragility: packing differences and platform-specific struct layout are critical.
- Enum numeric stability matters; changing values breaks cross-process protocol compatibility.
- Union/interop warning appears explicitly (`VREvent_Data_t` changes require manual sync with interop generators).
- Many legacy/deprecated paths coexist with newer systems (`IVRInput` replacing legacy controller APIs), easy to misuse.
- Texture submission paths are API/backend-specific; wrong `ETextureType`/device pairing causes compositor errors.

### Study notes
- Treat this as **spec**, not implementation.
- For practical tracing:
  1. Start with `IVRSystem` + `IVRCompositor` frame loop (`WaitGetPoses` → `Submit`).
  2. Map events via `EVREventType` + `VREvent_Data_t`.
  3. For UI/tooling, follow `IVROverlay`, `IVRApplications`, `IVRSettings`.
  4. Always verify interface version strings against the runtime.
- Chunk ends mid-`IVRSpatialAnchors` declaration; remaining API surface is in chunk 2.

### Chunk 2: `chunk-2f1c8d1eadb6-00002-of-00002`

### CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h` (bytes 262144-278792)

**Purpose**
- Defines late-header OpenVR client access patterns: interface version constants, init/shutdown entry points, and lazy retrieval of subsystem interfaces through `COpenVRContext`.
- Exposes debug and spatial-anchor APIs needed by higher-level VR runtime/client code.

**Important symbols and configuration**
- `IVRSpatialAnchors` (tail end shown): `GetSpatialAnchorPose`, `GetSpatialAnchorDescriptor`; version string `IVRSpatialAnchors_Version = "IVRSpatialAnchors_001"`.
- `EVRDebugError`, `VrProfilerEventHandle_t`, `IVRDebug` with profiler events and `DriverDebugRequest`; version `IVRDebug_Version = "IVRDebug_001"`.
- Runtime/global API functions: `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetRuntimePath`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Back-compat typedef aliases (`HmdError`, `Hmd_Eye`, etc.) for older SDK naming.
- `COpenVRContext`: caches interface pointers (`IVRSystem`, `IVRCompositor`, `IVRInput`, `IVRDebug`, etc.), with `CheckClear()` invalidation via `VR_GetInitToken`.
- Internal helpers: `VR_InitInternal2`, `VR_ShutdownInternal`, plus inline wrappers (`VRSystem()`, `VRCompositor()`, ...).

**Dependencies**
- Relies on earlier declarations/macros in `openvr.h`: interface classes (`IVR*`), enums (`EVRInitError`, `EVRApplicationType`), typedefs, and calling/export macros (`VR_INTERFACE`, `VR_CALLTYPE`, `VR_OUT_STRING`).
- Depends on runtime-provided interface strings and `VR_GetGenericInterface` ABI contract.

**Integration role**
- Serves as the client-facing glue layer between app/proton-side code and dynamically loaded OpenVR runtime interfaces.
- Centralizes interface acquisition and lifecycle coupling to init token changes, reducing repeated boilerplate in callers.

**Risks / edge cases**
- Thread-safety risk: global token/context access (`VRToken`, static module context) appears unsynchronized.
- `VRIOBuffer()` accessor lacks `CheckClear()` unlike most others, so stale pointer behavior across re-init cycles is possible if only this accessor is used.
- `VR_GetGenericInterface` errors are mostly ignored after call; callers may get null pointers without explicit diagnostics.
- `OpenVRInternal_ModuleContext()` uses a low-level cast over a `void*` buffer (“bypass zero-init constructor”); this is brittle/ABI-sensitive.
- Interface pointers become invalid after `VR_Shutdown`; external cached pointers can become dangling.

**Study notes**
- `VR_Init` flow: calls `VR_InitInternal2` -> stores token -> clears context -> validates `IVRSystem` version -> retrieves `IVRSystem` or shuts down with `InterfaceNotFound`.
- Token-based invalidation is the key lifecycle mechanism; understanding when token changes is critical for safe long-running integrations.
- `IVRDebug::DriverDebugRequest` is a direct driver command channel (response truncation behavior explicitly documented).
