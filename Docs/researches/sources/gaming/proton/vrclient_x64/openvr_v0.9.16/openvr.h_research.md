# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.16/openvr.h

Source group: `group-018239-8536bd9deec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.16/openvr.h`

### Purpose
Generated C++ API surface for OpenVR 0.9.16 (Valve), defining core data types, enums, ABI/export macros, interface classes, and global entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, etc.). It is the contract layer between client apps (or Proton shims) and the SteamVR/OpenVR runtime.

### Important symbols and configuration
- ABI/packing:
  - `#pragma pack(push, 4)` on Linux/macOS, `8` elsewhere to keep struct layout stable across platforms/word sizes.
  - `VR_INTERFACE` and `VR_CALLTYPE` control symbol visibility/calling convention (`__declspec`/`__attribute__`, `__cdecl` on Win32).
- Core math/types:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors, `Texture_t`, `TrackedDevicePose_t`, `VREvent_t`.
- Key enums/constants:
  - Device/event/state/property enums (`ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, etc.).
  - Fixed sizes like `k_unMaxTrackedDeviceCount`, `k_unMaxPropertyStringSize`.
- Major interfaces + version strings:
  - `IVRSystem` (`IVRSystem_011`)
  - `IVRApplications` (`_003`)
  - `IVRSettings` (`_001`)
  - `IVRChaperone` (`_003`)
  - `IVRChaperoneSetup` (`_005`)
  - `IVRCompositor` (`_011`)
  - `IVRNotifications` (`_002`)
  - `IVROverlay` (`_010`)
  - `IVRRenderModels` (`_004`)
  - `IVRExtendedDisplay` (`_001`)
- Compatibility layer:
  - Legacy typedef aliases (older SDK names mapped to newer enums/types).

### Dependencies
- Direct include: `<stdint.h>`.
- Runtime dependency implied by exported functions: OpenVR runtime/vrclient implementation must provide matching interface versions and ABI.
- Uses C++ features (`namespace`, abstract classes, default args, `nullptr` in some interfaces), so C++ compilation is expected.

### Integration role
- Single authoritative interface definition consumed by OpenVR client code and loaders.
- In Proton context, likely used by vrclient compatibility layer to match SteamVR ABI exactly (method order/signatures, struct packing, enum values).
- `VR_GetGenericInterface` + `*_Version` strings provide late-bound interface negotiation.

### Risks / sharp edges
- ABI fragility: changing packing, enum values, struct field order, or virtual method order breaks binary compatibility.
- Version mismatch risk: requesting wrong `IVR*_*` string can fail at runtime.
- Event union coupling: `VREvent_Data_t` comment explicitly warns interop updates are required if changed.
- Deprecated/limited paths: `IVRExtendedDisplay` explicitly not recommended and incompatible with compositor/direct mode.
- Mixed API-era assumptions (old aliases, older interface revisions) can cause confusion in modern codebases.

### Study notes
- Treat as ABI spec, not business logic.
- When tracing behavior, map by interface:
  - Tracking/input/properties in `IVRSystem`
  - Frame submission/timing in `IVRCompositor`
  - UI/dashboard/input routing in `IVROverlay`
- For debugging init failures, start with `EVRInitError` + `VR_GetVRInitErrorAsSymbol`.
- For compatibility auditing, verify three things first: struct packing, interface version strings, and calling convention/export macros.

