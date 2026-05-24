# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.5/openvr.h

Source group: `group-018245-aea75daaa663`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v0.9.5/openvr.h`

**Purpose**
- Monolithic, generated OpenVR C++ API header (Valve, `openvr_v0.9.5`) defining the ABI contract between VR apps and the VR runtime (`vrclient`).
- Combines core type definitions plus interface classes for system, chaperone, compositor, overlays, notifications, and render models.

**Important symbols and configuration**
- ABI/packing:
  - `#pragma pack(push, 4)` on Linux/macOS, `push, 8` elsewhere.
  - `VR_INTERFACE` export/import macro and `VR_CALLTYPE` (`__cdecl` on Windows).
- Core constants/types:
  - `k_unMaxTrackedDeviceCount=16`, `TrackedDeviceIndex_t`, `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`.
  - Event system: `EVREventType`, `VREvent_t`, `VREvent_Data_t` union.
  - Device/property model: `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
- Main interfaces and versions:
  - `IVRSystem_Version = "IVRSystem_005"`
  - `IVRChaperone_Version = "IVRChaperone_002"`
  - `IVRCompositor_Version = "IVRCompositor_007"`
  - `IVROverlay_Version = "IVROverlay_003"`
  - `IVRRenderModels_Version = "IVRRenderModels_001"`
  - `IVRNotifications_Version = "IVRNotifications_001"` (comment says not yet implemented)
- Entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, and typed accessors (`VRSystem()`, `VRCompositor()`, etc.).

**Dependencies**
- Only includes `<stdint.h>` directly; otherwise self-contained declarations.
- Runtime dependency is external VR client library providing these exported functions/interfaces.
- Graphics integration is API-agnostic via `GraphicsAPIConvention` and `void*` texture handles (DirectX/OpenGL semantics encoded by enum).

**Integration role**
- Serves as the low-level compatibility contract for Proton/Wine-side VR client interop in this repo path.
- Consumers initialize once, query versioned interfaces, then drive:
  - tracking (`GetDeviceToAbsoluteTrackingPose` / `WaitGetPoses`)
  - rendering submit (`Submit`)
  - input/events (`PollNextEvent`, controller state)
  - overlays and chaperone bounds.

**Risks / sharp edges**
- ABI fragility: packing, bool layout, calling convention, and interface version strings must exactly match runtime.
- Version drift risk: this is an old API snapshot (`0.9.5`); newer runtimes/features may not align.
- Memory/ownership risk: APIs return/fill raw pointers and buffers; caller must size buffers and free render models correctly.
- State/focus pitfalls: compositor focus/input capture and overlay permissions can cause behavior differences across processes.
- Partial/disabled surface: `IVRControlPanel` is `#if 0` (not active); notifications interface marked not implemented.

**Study notes**
- Start from lifecycle: `VR_Init` → interface acquisition (`VR_GetGenericInterface` or typed getters) → per-frame tracking/render/event loops → `VR_Shutdown`.
- Track data-model relationships:
  - device index ↔ class ↔ properties ↔ pose/event/controller state.
- Pay attention to explicit comments indicating contract assumptions (tracking origins, chaperone geometry, distortion coordinates, hidden-area mesh usage).
- Keep interface-version constants handy; they are central to successful binding.

