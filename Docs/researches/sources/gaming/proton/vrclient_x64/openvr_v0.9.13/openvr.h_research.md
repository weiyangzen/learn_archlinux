# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.13/openvr.h

Source group: `group-018236-52fd38959e22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.13/openvr.h`

### Purpose
Generated OpenVR C++ API surface for SDK-era `0.9.13`. It defines the ABI contract (types, enums, interfaces, calling conventions, exported entry points) used by VR apps and runtime components.

### Important symbols and configuration
- Core ABI/layout controls:
  - `#pragma pack(push, 4)` on Linux/macOS, `pack(8)` elsewhere.
  - `VR_INTERFACE` (`dllimport/dllexport` or visibility attr) and `VR_CALLTYPE` (`__cdecl` on Windows).
- Foundational types:
  - Math/pose types: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors.
  - Device/texture/event types: `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`, `VREvent_Data_t`.
- Major interfaces (pure virtual):
  - `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`,
    `IVRCompositor`, `IVRNotifications`, `IVROverlay`, `IVRRenderModels`,
    `IVRTrackedCamera`, `IVRExtendedDisplay`.
- Interface version gates:
  - e.g. `IVRSystem_Version = "IVRSystem_010"`, `IVRCompositor_Version = "IVRCompositor_009"`, etc.
- Runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, and typed getters (`VRSystem()`, `VRCompositor()`, ...).
- Compatibility aliases:
  - Legacy typedefs (`HmdError`, `Hmd_Eye`, etc.) for older SDK naming.

### Dependencies
- Direct include: `<stdint.h>`.
- Heavy reliance on platform/compiler preprocessor branches for ABI consistency.
- No implementation here; expects runtime-provided symbols (OpenVR client/runtime library).

### Integration role
This header is the contract boundary between app/client code and VR runtime in Proton’s VR client stack. Compile-time code binds to interface definitions/version strings; runtime resolves concrete interfaces via `VR_Init` + `VR_GetGenericInterface`.

### Risks / sharp edges
- ABI fragility:
  - Struct packing, `bool` layout, calling convention, and enum width must match runtime exactly.
- Version mismatch:
  - Wrong `IVR*_*Version` string leads to interface acquisition failures.
- Lifetime/ownership pitfalls:
  - Interface pointers invalid after `VR_Shutdown`.
  - Render model/texture and camera frame APIs require explicit release/free patterns.
- Event/data coupling:
  - `VREvent_Data_t` union comment warns manual sync with interop tooling (`openvr_interop.cs.py`).
- Legacy/deprecated path confusion:
  - Old typedef aliases can hide migrations and type intent.

### Study notes
- Read in this order for comprehension: base types/enums -> `IVRSystem` -> compositor/overlay -> render models/camera -> global init/factory API.
- Track coordinate-space assumptions closely (`TrackingUniverse*`, eye transforms, seated vs standing).
- Treat this file as ABI spec, not business logic; behavior is primarily documented via method comments and runtime contracts.

