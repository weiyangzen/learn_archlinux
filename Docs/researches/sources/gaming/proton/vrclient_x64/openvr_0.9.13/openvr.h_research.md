# Research: sources/gaming/proton/vrclient_x64/openvr_0.9.13/openvr.h

Source group: `group-018230-40ce1eb67ac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_0.9.13/openvr.h`

### Purpose
Single generated OpenVR SDK header (v0.9.13-era) defining the full client-side ABI: math/types, enums, event payloads, interface classes, and exported entry points (`VR_Init`, `VR_Shutdown`, `VRSystem()`, etc.).

### Important symbols and configuration
- **ABI/packing controls**
  - `#pragma pack(push, 4)` on Linux/macOS, `8` elsewhere.
  - `VR_INTERFACE`, `VR_CALLTYPE` control export/import and calling convention.
- **Core data types**
  - Pose/math: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion_t`.
  - Device/runtime: `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`, `VRControllerState_t`.
- **Key enums**
  - Device/tracking: `ETrackedDeviceClass`, `ETrackingUniverseOrigin`, `ETrackingResult`.
  - Runtime/error: `EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRApplicationError`.
  - Events/input: `EVREventType`, `EVRButtonId`, `EVRControllerAxisType`.
- **Primary interfaces**
  - `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRRenderModels`, `IVRTrackedCamera`,
    `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`, `IVRExtendedDisplay`, `IVRNotifications`.
  - Version gates via strings like `IVRSystem_Version = "IVRSystem_010"`.

### Dependencies
- Direct include: `<stdint.h>`.
- Heavy reliance on platform/compiler macros (`_WIN32`, `__linux__`, `__APPLE__`, visibility attributes).
- C++ virtual interface model; consumers must link against/load OpenVR runtime exports.

### Integration role
Defines the contract between VR client code and the OpenVR runtime DLL/SO. In this repo path, it serves as a pinned ABI surface for Proton `vrclient_x64` compatibility work, including interface-version negotiation and struct layout stability.

### Risks / gotchas
- **ABI fragility**: wrong packing/calling convention breaks runtime calls.
- **Version mismatch**: interface string mismatch (`IVR*_*`) causes `VRInitError_Init_InterfaceNotFound`.
- **Lifetime/ownership**: many returned pointers/frames/textures are runtime-owned or require explicit release (`ReleaseVideoStreamFrame`, `FreeRenderModel`, `FreeTexture`).
- **Buffer sizing**: many APIs are “size-returning”; under-sized buffers return truncation/error.
- **Stateful sequencing**: APIs require correct order (`VR_Init` before interface access, camera enable before stream, etc.).
- **Legacy snapshot**: this is an old API generation; behavior/coverage differs from newer OpenVR/OpenXR-era stacks.

### Study notes
- Start from lifecycle path: `VR_Init` -> `VRSystem()`/`VR_GetGenericInterface()` -> per-interface usage -> `VR_Shutdown`.
- Build a quick map of “interface version string -> class” before any wrapper changes.
- Treat comments about timing, pose origin, and compositor submit flow as behavioral contract, not just documentation.
- Prioritize reviewing `IVRSystem`, `IVRCompositor`, and `IVROverlay` first; they drive most runtime interaction surfaces.

