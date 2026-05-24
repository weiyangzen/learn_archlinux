### `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h` (chunk `00002/00002`)

**Purpose**
- This tail section defines late-stage public API glue for OpenVR:
  - `IVRDebug` interface (profiling + driver debug request channel).
  - Global init/runtime query APIs (`VR_Init`, `VR_Shutdown`, runtime presence/path/error helpers).
  - `COpenVRContext`, a lazy interface cache and global accessor hub (`VRSystem()`, `VRCompositor()`, etc.).

**Important symbols/config**
- `EVRDebugError`, `VrProfilerEventHandle_t`, `IVRDebug`, `IVRDebug_Version = "IVRDebug_001"`.
- Runtime entrypoints:
  - `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetRuntimePath`.
  - `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Compatibility typedefs for old SDK naming (`HmdError`, `TrackedDeviceClass`, etc.).
- `VRToken()` static token + `COpenVRContext::CheckClear()` to invalidate cached interfaces when init token changes.
- Internal hooks used by wrapper init/shutdown:
  - `VR_InitInternal2(...)`
  - `VR_ShutdownInternal()`.

**Dependencies**
- Relies on many interface types/version constants declared elsewhere in `openvr.h` (e.g., `IVRSystem`, `IVRInput`, `IVRSpatialAnchors`, etc.).
- Depends on runtime-loaded `vrclient` implementation behind `VR_GetGenericInterface` and `VR_InitInternal2`.

**Integration role**
- This is the ergonomic app-facing layer: app calls `VR_Init`, then uses global accessors (`VRCompositor()`, `VRInput()`, etc.) instead of manually querying each interface.
- `COpenVRContext` centralizes pointer caching and reduces repeated interface lookup overhead.

**Risks / edge cases**
- Interface pointers become invalid after `VR_Shutdown`; misuse can cause stale-pointer bugs.
- Most accessor methods ignore `EVRInitError` from `VR_GetGenericInterface`; failures surface as null pointers only.
- Inconsistency: `VRIOBuffer()` in this snippet does not call `CheckClear()` before cache use, unlike most other accessors; possible stale cache behavior across re-init cycles.
- `OpenVRInternal_ModuleContext()` uses a raw static buffer and cast to bypass constructor; low-level pattern may have readability/maintenance risk and unclear thread-safety guarantees.

**Study notes**
- Init flow worth memorizing:
  1. `VR_InitInternal2` sets token.
  2. Context cache `Clear()`.
  3. Validate `IVRSystem_Version`.
  4. Return `VRSystem()` or fail with `VRInitError_Init_InterfaceNotFound`.
- `DriverDebugRequest` response is capped (doc says up to 32k, truncates to caller buffer, returns required/actual size including null).
- This chunk starts mid-comment from `IVRSpatialAnchors`; full anchor descriptor semantics are partially outside this view.
