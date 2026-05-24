# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.1/openvr.h

Source group: `group-018251-88ba748aad18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.1/openvr.h`

### Purpose
- Monolithic OpenVR C++ API header (generated, “do not modify”) for runtime/client integration.
- Defines ABI-stable types, enums, structs, interface classes, version strings, and global init/shutdown helpers used to talk to the OpenVR runtime (`vrclient`/SteamVR).

### Important Symbols and Configuration
- Core math/pose types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`.
- ABI-sensitive packing:
  - `#pragma pack(push, 4)` on Linux/macOS, `push, 8` otherwise.
- Platform linkage/calling macros:
  - `VR_INTERFACE` (`dllimport/dllexport` or visibility attribute)
  - `VR_CALLTYPE` (`__cdecl` on Windows).
- Global runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetInitToken`.
- Interface version pins (critical):
  - `IVRSystem_012`, `IVRCompositor_015`, `IVROverlay_012`, `IVRApplications_005`, `IVRSettings_001`, etc.
- Large enum/config surface:
  - Device/property/event/error domains (`EVRInitError`, `ETrackedDeviceProperty`, `EVREventType`, compositor/overlay/render model/camera/screenshot errors).
- Settings key constants:
  - Sections/keys like `steamvr`, `driver_lighthouse`, `driver_null`, `camera`, `audio`, `collisionBounds`.

### Dependencies
- Direct: `<stdint.h>`.
- Runtime dependency: OpenVR runtime and matching interface versions retrieved via `VR_GetGenericInterface`.
- Graphics API assumptions encoded in types/flags for DX/OpenGL texture handoff and compositor submit paths.

### Integration Role
- Serves as the contract layer between client code (here, Proton VR client side) and OpenVR runtime services:
  - Tracking and pose acquisition (`IVRSystem`, `IVRCompositor`)
  - Overlay/dashboard input/render (`IVROverlay`)
  - Chaperone bounds/config (`IVRChaperone`, `IVRChaperoneSetup`)
  - Render model loading (`IVRRenderModels`)
  - App lifecycle/settings/screenshots/tracked camera.
- `COpenVRContext` caches interface pointers and invalidates them when `VR_GetInitToken()` changes.

### Risks
- ABI fragility:
  - Struct packing, `bool` layout, union layout (`VREvent_Data_t`) must match runtime exactly.
- Version mismatch:
  - Hardcoded interface version strings can fail on different runtime revisions.
- Lifetime/state hazards:
  - Interface pointers become invalid after `VR_Shutdown`.
  - Token-based cache invalidation depends on correct init/shutdown ordering.
- Deprecated/limited paths remain exposed:
  - Extended display interface warns against production use.
  - Some compositor screenshot methods marked legacy.
- Thread-safety is not explicit for global context/cache helpers.

### Study Notes
- Treat this header as an ABI spec first, API guide second.
- For reverse/research tasks, prioritize:
  - Interface version constants
  - Event/property numeric ranges (including vendor-reserved ranges)
  - Initialization flow (`VR_InitInternal` → token → `VR_GetGenericInterface`).
- Any wrapper/shim should preserve packing/calling conventions and avoid altering struct definitions.

