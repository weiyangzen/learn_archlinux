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
