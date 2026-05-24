# Research: sources/gaming/proton/vrclient_x64/openvr_v2.7.1/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.7.1/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.7.1/openvr.h/chunk-50052985eafd-00001-of-00002_research.md` |
| 2 | 262144-284266 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.7.1/openvr.h/chunk-50052985eafd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-50052985eafd-00001-of-00002`

## `openvr.h` (CHUNK: bytes 0–262144) — Research Notes

### Purpose
This chunk is the ABI-defining front half of Valve OpenVR 2.7.1 (`k_nSteamVRVersionMajor=2, Minor=7, Build=1`) used by Proton’s `vrclient_x64`. It defines core math/types, error/event/property enums, and major interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.) that apps use to talk to SteamVR runtime/drivers.

### Important symbols / configuration
- **Versioning & ABI**
  - Interface version strings (e.g., `IVRSystem_022`, `IVRCompositor_028`, `IVROverlay_028`, `IVRInput_010`) are the runtime binding keys.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Annotation macros for codegen/contracts: `VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.
- **Core data model**
  - Coordinate/math structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors.
  - Texture transport: `Texture_t`, `ETextureType`, `EColorSpace`, submit flags (`EVRSubmitFlags`), Vulkan/D3D12 payload structs.
  - Packed compatibility structs for Linux/macOS (`#pragma pack(push,4)` in selected legacy structs like `VREvent_t`, `VRControllerState001_t`, `RenderModel_t`).
- **High-cardinality enums**
  - `ETrackedDeviceProperty` (large numeric property namespace).
  - `EVREventType` (broad runtime/app/overlay/input/system event bus).
  - Initialization/runtime errors: `EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, etc.
- **Settings schema surface**
  - Large string-key registry under `IVRSettings` (`k_pch_SteamVR_*`, `k_pch_Camera_*`, `k_pch_audio_*`, etc.), effectively a stable configuration contract.

### Dependencies
- Direct include: `<stdint.h>`, later `<string>`.
- Forward-declared external graphics types to avoid hard include coupling:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, `VkPhysicalDevice_T`, `VkQueue_T`.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime dependency implied on SteamVR services/processes (`vrserver`, compositor, dashboard, drivers).

### Integration role
- Acts as the canonical C++ interface boundary between:
  - VR applications (scene/overlay/utility/openxr bridge types),
  - SteamVR runtime services/compositor,
  - device drivers/render-model/input/camera subsystems.
- In Proton context, this header anchors symbol/struct parity needed for Windows-targeted VR apps running on Linux.

### Risks / gotchas
- **ABI fragility:** packing/alignment and enum numeric values must not drift.
- **Deprecated APIs coexist:** legacy controller APIs alongside action-based `IVRInput`; easy to mix incorrectly.
- **Backend mismatch risks:** wrong `ETextureType`/GPU adapter selection causes `TextureIsOnWrongDevice`-class failures.
- **Threading/timing hazards:** compositor explicit timing APIs have strict queue/thread usage constraints.
- **Event/property sprawl:** easy to miss critical events/properties without a domain-specific filter.

### Study notes
- Treat this file as an **ABI spec**, not implementation.
- Build a map by subsystem: `System`, `Compositor`, `Overlay`, `Input`, `Settings`, `RenderModels`, `TrackedCamera`.
- Track interface version strings and struct packing points first; they are highest-impact for compatibility debugging.
- This chunk ends mid-definition of `IVRSpatialAnchors`; remaining API surface is in the next chunk.

### Chunk 2: `chunk-50052985eafd-00002-of-00002`

## CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v2.7.1/openvr.h` (bytes `262144-284266`)

### Purpose
This chunk defines late-stage OpenVR client-facing interfaces and the inline runtime access layer:
- `IVRSpatialAnchors` methods for creating/querying persistent physical anchors.
- `IVRDebug` for profiler events and driver debug RPC-style requests.
- `IVRIPCResourceManagerClient` for tracked shared Vulkan/DMA-BUF resources.
- Global init/shutdown/interface lookup APIs plus `COpenVRContext` lazy interface cache and convenience accessors (`VRSystem()`, `VRCompositor()`, etc.).

### Important symbols and configuration
- Version identifiers:
  - `IVRSpatialAnchors_Version = "IVRSpatialAnchors_001"`
  - `IVRDebug_Version = "IVRDebug_001"`
  - `IVRIPCResourceManagerClient_Version = "IVRIPCResourceManagerClient_001"`
- Spatial anchor APIs:
  - `CreateSpatialAnchorFromDescriptor`, `CreateSpatialAnchorFromPose`, `GetSpatialAnchorPose`, `GetSpatialAnchorDescriptor`
  - Uses `EVRSpatialAnchorError`, `SpatialAnchorHandle_t`, `SpatialAnchorPose_t`, `ETrackingUniverseOrigin`
- Debug APIs:
  - `EmitVrProfilerEvent`, `BeginVrProfilerEvent`, `FinishVrProfilerEvent`, `DriverDebugRequest`
  - Uses `VrProfilerEventHandle_t`, `EVRDebugError`
- IPC resource manager APIs:
  - Vulkan image/buffer/semaphore creation and refcounting (`RefResource`, `UnrefResource`)
  - Linux DMA-BUF discovery/import (`GetDmabufFormats`, `GetDmabufModifiers`, `ImportDmabuf`, `ReceiveSharedFd`)
- Runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`
  - Internal bridge: `VR_InitInternal2`, `VR_ShutdownInternal`
- `COpenVRContext`:
  - Caches many interface pointers lazily.
  - `CheckClear()` invalidates cache when `VR_GetInitToken()` changes.
  - `OpenVRInternal_ModuleContext()` uses static raw storage and bypasses constructor, then relies on explicit `Clear()`.

### Dependencies
- Heavy dependence on OpenVR core types/interfaces declared earlier in file (`IVRSystem`, `EVRInitError`, `EVRApplicationType`, `TrackedDeviceIndex_t`, etc.).
- Graphics interop dependencies are implicit via numeric Vulkan/DRM fields (`VkFormat`, DRM format/modifier IDs, fd lifecycle).
- Platform-specific behavior is explicit for Linux-only DMA-BUF methods.

### Integration role
- This is the key consumer-side binding layer for applications (and compatibility layers like Proton) to:
  - Initialize runtime.
  - Resolve versioned interfaces.
  - Access subsystems through a stable convenience API with lazy caching.
- IPC resource manager methods enable cross-process GPU resource sharing pathways that are critical for compositor/app interop on Vulkan/Linux.
- Spatial anchor and debug APIs provide higher-level runtime features without exposing driver internals directly.

### Risks and edge cases
- Interface lifetime hazard: all cached pointers are invalid after `VR_Shutdown`; callers must respect init/shutdown boundaries.
- Version mismatch path: `VR_Init` checks `IVRSystem_Version`; failure leads to shutdown and `VRInitError_Init_InterfaceNotFound`.
- `VRIOBuffer()` accessor in this chunk does not call `CheckClear()` unlike most others, which may create stale-pointer risk if token changes.
- Raw static storage + cast in `OpenVRInternal_ModuleContext()` relies on manual zero-init assumptions; fragile if class layout/init expectations change.
- DMA-BUF API ownership rules are easy to misuse (caller must close FDs; `ImportDmabuf` duplicates incoming fd and does not take ownership).
- `DriverDebugRequest` truncates responses if buffer is small; callers must size/read carefully.

### Study notes
- Track the token-based cache invalidation model (`VRToken` + `VR_GetInitToken`) since it governs safe reuse of interfaces.
- For Linux graphics paths, map each method to explicit fd/refcount ownership in notes/tests.
- Cross-check earlier file sections for related event enums/errors (especially spatial anchor completion/update signaling).
- Treat version strings as ABI contract points; compatibility logic should always gate on `VR_IsInterfaceVersionValid`.
