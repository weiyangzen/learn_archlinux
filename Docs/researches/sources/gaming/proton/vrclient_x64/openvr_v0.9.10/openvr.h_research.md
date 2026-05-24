# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.10/openvr.h

Source group: `group-018233-584c2dfc9c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.10/openvr.h`

**Purpose**
- Monolithic, auto-generated C++ API header for OpenVR (`openvr_v0.9.10`) exposing core VR runtime types, enums, ABI macros, and interface vtables.
- Defines both low-level data layout (`vrtypes`) and high-level runtime entry points (`VR_Init`, `VR_Shutdown`, interface getters).

**Important symbols and configuration**
- ABI/layout controls:
  - `#pragma pack(push, 4)` on Linux/macOS and `push, 8` elsewhere to preserve cross-platform struct layout.
  - `VR_INTERFACE` and `VR_CALLTYPE` macros define export/import and calling convention.
- Core math/tracking structs:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion_t`, `TrackedDevicePose_t`.
- Device/property model:
  - `TrackedDeviceIndex_t`, `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
- Event system:
  - `EVREventType`, `VREvent_Data_t` union, `VREvent_t`.
- Controller model:
  - `EVRButtonId`, `VRControllerAxis_t`, `VRControllerState_t`, `ButtonMaskFromId`.
- Main interfaces and pinned versions:
  - `IVRSystem_Version = "IVRSystem_006"`
  - `IVRApplications_001`, `IVRSettings_001`, `IVRChaperone_002`, `IVRCompositor_008`, `IVRNotifications_001`, `IVROverlay_005`, `IVRRenderModels_001`.
- Global runtime functions:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, and typed getters (`VRSystem`, `VRCompositor`, etc.).

**Dependencies**
- Direct include dependency is minimal: `<stdint.h>`.
- Heavy compile-time dependence on platform macros (`_WIN32`, `__linux__`, `__APPLE__`, GCC/Clang checks).
- Runtime dependence is external: OpenVR runtime/server, drivers, compositor process, and IPC-backed services implied by interface methods.

**Integration role**
- Serves as the ABI contract between client code and the VR runtime in this Proton/VR client tree.
- Interface version strings are critical for `VR_GetGenericInterface` resolution; callers must request exact versions.
- Centralizes all major subsystems: tracking, compositor submission, overlays, app lifecycle, settings, chaperone bounds, render model loading.

**Risks and pitfalls**
- ABI fragility:
  - Struct packing/calling convention mismatches will break binary compatibility.
  - `VREvent_Data_t` union changes require synchronized interop updates (explicit comment references `openvr_interop.cs.py`).
- Version lock-in:
  - Hardcoded interface version constants can fail against newer/older runtimes.
- Incomplete/unstable surface:
  - `IVRControlPanel` is compiled out (`#if 0`).
  - `IVRNotifications` explicitly marked “not yet implemented.”
- API-era limitations:
  - Older naming/typing patterns (`HmdError`, legacy enum ranges) may differ from newer OpenVR headers.

**Study notes**
- Read in this order for onboarding:
  1. `VR_Init`/`VR_Shutdown` + `EVRApplicationType`
  2. `IVRSystem` (tracking/properties/events/controller state)
  3. `IVRCompositor` (`WaitGetPoses`, `Submit`, frame timing)
  4. `IVROverlay` and `IVRRenderModels` for UI/device visuals
- Track all `*_Version` constants during reverse engineering or shim work; they are the compatibility keys.
- Treat this header as generated source-of-truth for wire/ABI layout, not as a place for manual edits.

