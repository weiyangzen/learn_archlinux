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
