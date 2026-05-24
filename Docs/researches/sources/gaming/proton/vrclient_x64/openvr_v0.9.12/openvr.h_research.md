# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.12/openvr.h

Source group: `group-018235-12eeb7257143`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.12/openvr.h`

**Purpose**
- Monolithic, generated OpenVR SDK header (v0.9.12-era) defining the full client-facing VR API contract: core types, enums, interface classes, and exported entry points.
- Serves as ABI boundary between app/client code and the VR runtime (`vrclient`/SteamVR-style backend).

**Important symbols / configuration**
- ABI/packing controls:
  - `#pragma pack(push, 4)` on Linux/macOS vs `8` elsewhere.
  - `VR_INTERFACE` + `VR_CALLTYPE` for export/import and calling convention.
- Core types/constants:
  - Pose/math structs (`HmdMatrix34_t`, `HmdMatrix44_t`, vectors, quaternions).
  - Device/event/property enums (`ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, etc.).
  - Limits like `k_unMaxTrackedDeviceCount`, `k_unMaxPropertyStringSize`.
- Interface version pins:
  - `IVRSystem_Version = "IVRSystem_009"`, plus `IVRCompositor_009`, `IVROverlay_007`, etc.
- Runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, and typed accessors (`VRSystem()`, `VRCompositor()`, ...).
- Notable lifecycle/lifetime contracts:
  - Interfaces valid until `VR_Shutdown`.
  - Render model/texture memory must be freed via API.
  - Tracked camera frames are ref-counted and require `ReleaseVideoStreamFrame`.

**Dependencies**
- Direct include dependency is minimal (`<stdint.h>`), but this file internally aggregates many logical OpenVR headers (`vrtypes`, `ivrsystem`, `ivrcompositor`, `ivroverlay`, etc.).
- Depends on C++ compilation (namespaces/classes) plus platform compiler macros (`_WIN32`, `__APPLE__`, GCC/Clang-style attributes).

**Integration role**
- Central contract for Proton-side VR client compatibility in this repo path (`vrclient_x64`), likely used to match historical OpenVR runtime behavior and interface IDs.
- Enables dynamic interface lookup/version negotiation via `VR_GetGenericInterface`.
- Bridges multiple subsystems: tracking, compositor submission, overlays, settings, chaperone bounds, render models, notifications, tracked camera, extended display.

**Risks / sharp edges**
- ABI fragility:
  - Struct packing, `bool` layout, and compiler/platform differences can break binary compatibility.
- Version lock:
  - Hardcoded interface version strings mean runtime/header mismatch can fail at init or interface fetch.
- Manual resource management:
  - Raw pointers/textures/camera frames require explicit release; misuse causes leaks/stalls.
- Threading/ordering hazards:
  - Compositor calls (`WaitGetPoses`, `Submit`, `PostPresentHandoff`) are timing-sensitive.
- Legacy drift:
  - Contains deprecated aliases and partially disabled interfaces (`IVRControlPanel` block), indicating transitional API surface.

**Study notes**
- Learn in this order for fastest comprehension:
  1. Startup/error flow: `VR_Init` + `EVRInitError` + version strings.
  2. Frame loop: `IVRSystem` pose fetch + `IVRCompositor::Submit/WaitGetPoses`.
  3. Input/events: `VREvent_t`, `VRControllerState_t`, focus capture.
  4. UI surfaces: `IVROverlay` lifecycle and texture submission.
  5. Asset/camera extras: `IVRRenderModels`, `IVRTrackedCamera`.
- Treat this header as ABI spec first, implementation guide second.

