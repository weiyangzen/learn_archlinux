# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.2/openvr.h

Source group: `group-018260-32e4cf71222d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.2/openvr.h`

### Purpose
Generated OpenVR C++ API header for a specific SDK snapshot (`openvr_v1.0.2`), defining ABI-stable types, enums, interface contracts, and loader entrypoints used by clients to talk to the SteamVR/OpenVR runtime (`vrclient`).

### Important symbols and configuration
- Core math/pose/types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureBounds_t`.
- ABI controls:
  - `#pragma pack(push, 4|8)` varies by platform/compiler to force consistent struct layout.
  - `VR_INTERFACE`, `VR_CALLTYPE` control export/import and calling convention.
- Runtime bootstrap:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`, `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`.
- Versioned interfaces (must match runtime exactly), e.g.:
  - `IVRSystem_Version = "IVRSystem_012"`
  - `IVRCompositor_Version = "IVRCompositor_016"`
  - `IVROverlay_Version = "IVROverlay_013"`
  - Plus `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, etc.
- Large enum surfaces define protocol constants:
  - device classes/properties (`ETrackedDeviceClass`, `ETrackedDeviceProperty`)
  - events (`EVREventType`)
  - init/runtime errors (`EVRInitError`, `EVRCompositorError`, `EVROverlayError`, etc.)
- `IVRSettings` also includes many known config section/key literals (`steamvr`, `driver_lighthouse`, `driver_null`, `camera`, `audio`, etc.).

### Dependencies
- Direct: `<stdint.h>`.
- Platform macros: `_WIN32`, `__linux__`, `__APPLE__`, GCC visibility attributes.
- External runtime implementation: all virtual interfaces and exported `VR_*` functions depend on the installed OpenVR/SteamVR runtime DLL/SO; header only provides contracts.

### Integration role
- Serves as the canonical interface boundary between this codebase (or Proton-side components) and OpenVR runtime.
- The inline `COpenVRContext` caches interface pointers and refreshes them when `VR_GetInitToken()` changes, centralizing lazy interface retrieval.
- Provides both low-level C exports and C++ convenience accessors (`VRSystem()`, `VRCompositor()`, etc.) for module-wide use.

### Risks
- ABI fragility: any packing/calling-convention mismatch breaks binary compatibility.
- Interface-version drift: hardcoded version strings can fail against different runtime versions (`VRInitError_Init_InterfaceNotFound` path).
- Generated-file nature: manual edits are unsafe and likely overwritten.
- Event/property surfaces are large and partially device-class-specific; misuse can silently return defaults plus error codes.
- Global static context/token pattern is convenient but can hide lifecycle issues if consumers use interfaces across `VR_Shutdown`/re-init boundaries.

### Study notes
- Treat this file as a protocol spec, not business logic.
- For usage tracing, focus first on:
  1. `VR_Init`/`VR_GetGenericInterface` call sites.
  2. `IVRSystem` pose/event/property methods.
  3. `IVRCompositor::WaitGetPoses` + `Submit` render loop.
  4. Overlay/application management (`IVROverlay`, `IVRApplications`).
- When debugging runtime failures, map returned enum errors to `*_NameFromEnum` helpers and verify interface version constants against runtime capabilities.

