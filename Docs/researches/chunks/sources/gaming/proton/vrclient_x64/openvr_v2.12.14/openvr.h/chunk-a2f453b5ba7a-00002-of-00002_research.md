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

