# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.4/openvr.h

Source group: `group-018244-fc5b31bbc2f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.4/openvr.h`

### Purpose
Generated C++ API header for OpenVR v0.9.4. It defines ABI-stable types, enums, interface vtables, version strings, and C entry points used by VR client/runtime integrations (e.g., Proton’s VR bridging layer).

### Important Symbols and Configuration
- Core math/types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion_t`, `TrackedDevicePose_t`.
- Packing/ABI controls:
  - `#pragma pack(push, 4)` on Linux/macOS, `push, 8` elsewhere.
  - Calling/export macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Device/constants:
  - `k_unMaxTrackedDeviceCount = 16`, `k_unTrackedDeviceIndex_Hmd = 0`, invalid index `0xFFFFFFFF`.
  - Property/event buffer sizes like `k_unTrackingStringSize`, `k_unMaxPropertyStringSize`.
- Key enums:
  - Tracking: `TrackingUniverseOrigin`, `HmdTrackingResult`, `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
  - Input/events: `EVREventType`, `EVRButtonId`, `EVRControllerAxisType`.
  - Overlay/compositor/chaperone errors and modes (`VROverlayError`, `VRCompositorError`, `ChaperoneCalibrationState`).
- Interfaces and version pins:
  - `IVRSystem_Version = "IVRSystem_005"`
  - `IVRChaperone_Version = "IVRChaperone_002"`
  - `IVRCompositor_Version = "IVRCompositor_007"`
  - `IVROverlay_Version = "IVROverlay_002"`
  - `IVRRenderModels_Version = "IVRRenderModels_001"`

### Dependencies
- Only direct include is `<stdint.h>`.
- Relies on compiler/platform macros (`_WIN32`, `__linux__`, `__APPLE__`, GCC/Clang visibility attributes).
- Uses pure virtual interfaces and exported global functions (`VR_Init`, `VR_GetGenericInterface`, etc.) to bind to runtime DLL/SO implementations.

### Integration Role
- Acts as the contract boundary between app/client and VR runtime.
- Runtime bootstrap path:
  - `VR_Init` -> get `IVRSystem` and optional interfaces.
  - `VR_GetGenericInterface` for explicit versioned interfaces.
  - `VR_Shutdown` invalidates pointers.
- Vtable interfaces segment responsibilities:
  - `IVRSystem`: display, tracking, properties, controller state/events.
  - `IVRCompositor`: pose wait/sync, frame submit, timing/fade/focus.
  - `IVROverlay`: overlay lifecycle, transforms, input, textures, dashboard.
  - `IVRChaperone`: play-area/bounds calibration data.
  - `IVRRenderModels`: controller/HMD model mesh + texture loading.

### Risks / Compatibility Concerns
- ABI fragility:
  - Struct packing and bool layout must match exactly across compiler/arch.
  - Interface version strings are hard requirements; mismatches break calls.
- Old API snapshot (v0.9.4):
  - Missing later OpenVR APIs/features; behavior may differ from modern runtime expectations.
- Event/union coupling:
  - `VREvent_Data_t` size/order sensitivity noted by comment about external interop update.
- Lifetime/ownership hazards:
  - Interface pointers invalid after `VR_Shutdown`.
  - Render model memory must be freed via `FreeRenderModel`.
- Platform-specific assumptions:
  - Several methods are Windows- or D3D-specific; cross-platform callers must gate usage.

### Study Notes
- Read this as an ABI spec first, not just C++ declarations.
- Track these first for debugging integration issues:
  - Interface version constants,
  - packing/calling macros,
  - `TrackedDeviceProperty` IDs and error enum mapping,
  - compositor submit/wait semantics (`WaitGetPoses` + `Submit`).
- The commented-out `IVRControlPanel` block indicates historical/deprecated surface kept for type forward declaration compatibility.

