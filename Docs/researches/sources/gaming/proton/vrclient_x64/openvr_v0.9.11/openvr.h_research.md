# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.11/openvr.h

Source group: `group-018234-d22298667d4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.11/openvr.h`

### Purpose
This generated header defines the OpenVR C++ client ABI (v0.9.11-era) used by apps/runtime glue: core math/types, event/property enums, and all major interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.), plus global entry points like `VR_Init`/`VR_GetGenericInterface`.

### Important symbols and configuration
- ABI/platform macros:
  - `#pragma pack(push, 4|8)` platform-dependent struct packing (Linux/macOS forces 4-byte packing for 32/64 consistency).
  - `VR_INTERFACE` (dllimport/export or visibility), `VR_CALLTYPE` (`__cdecl` on Win32).
- Core IDs/types:
  - `TrackedDeviceIndex_t`, `VROverlayHandle_t`, `VRNotificationId`.
  - Constants like `k_unMaxTrackedDeviceCount`, `k_unTrackedDeviceIndexInvalid`.
- Coordinate/math primitives:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors, `DistortionCoordinates_t`.
- Device/event/property model:
  - `TrackedDeviceClass`, large `TrackedDeviceProperty` enum, `TrackedPropertyError`.
  - `EVREventType`, `VREvent_t` + `VREvent_Data_t` union.
- Interface version pins (string contracts):
  - `IVRSystem_007`, `IVRCompositor_008`, `IVROverlay_006`, `IVRApplications_001`, etc.
- Runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, convenience getters (`VRSystem()`, `VRCompositor()`, ...).

### Dependencies
- Direct include: `<stdint.h>`.
- Implicit dependency on matching runtime implementation of the same interface-version strings and ABI packing/calling convention.
- Cross-interface type coupling (e.g., `TrackedDevicePose_t`, enums, and shared structs reused across system/compositor/overlay/camera APIs).

### Integration role
This is the contract boundary between client code (here, Proton VR client layer) and the OpenVR runtime DLL/SO. Correct behavior depends on exact binary compatibility: struct layout, enum values, vtable order, and interface version string selection.

### Risks
- ABI mismatch risk:
  - Wrong packing/calling convention breaks vtables/struct reads.
  - Using a different runtime/header version can silently misbind methods (`*_Version` strings must match).
- Lifetime/resource risk:
  - `VR_Shutdown` invalidates all interface pointers.
  - Render model and camera frame APIs require explicit release/free patterns.
- Event/union evolution risk:
  - `VREvent_Data_t` comment notes manual interop sync requirement; stale bindings can corrupt event decoding.
- Behavioral ambiguity:
  - Some comments indicate deprecated/unused/incomplete areas (`IVRControlPanel` largely disabled, notifications “not yet implemented”).

### Study notes
- Start with `IVRSystem` + `VR_Init`/`VR_GetGenericInterface` flow to understand bootstrap.
- Track interface version constants as compatibility gates.
- Treat all packed structs/enums as wire-level ABI; avoid local “cleanup” changes.
- For debugging integration issues, verify:
  1. selected interface version strings,
  2. platform packing path,
  3. pointer lifetime around `VR_Shutdown`,
  4. event union interpretation.

