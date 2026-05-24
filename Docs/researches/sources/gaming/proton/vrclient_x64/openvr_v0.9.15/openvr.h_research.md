# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.15/openvr.h

Source group: `group-018238-9eb7aa9a2205`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.15/openvr.h`

### Purpose
Defines the OpenVR 0.9.15 C++ ABI surface used by VR clients: core math/types, enums, event payloads, interface classes (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.), and exported entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, typed accessors).

### Important symbols and configuration
- ABI/layout controls:
  - `#pragma pack(push, 4)` on Linux/macOS vs `pack(8)` elsewhere.
  - `VR_INTERFACE` export/import macro and `VR_CALLTYPE` calling convention.
- Core tracking/render types:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors, `Texture_t`, `VRTextureBounds_t`, `TrackedDevicePose_t`.
- Device/property model:
  - `TrackedDeviceIndex_t`, `ETrackedDeviceClass`, `ETrackedDeviceProperty`, `ETrackedPropertyError`.
- Event system:
  - `EVREventType`, payload structs, `VREvent_Data_t` union, `VREvent_t`.
- Major interface version locks:
  - `IVRSystem_Version = "IVRSystem_011"`
  - `IVRApplications_003`, `IVRSettings_001`, `IVRChaperone_003`, `IVRChaperoneSetup_005`,
    `IVRCompositor_011`, `IVRNotifications_002`, `IVROverlay_010`, `IVRRenderModels_002`, `IVRExtendedDisplay_001`.
- Legacy compatibility typedefs at end map old SDK names to current enums/types.

### Dependencies
- Direct include dependency: `<stdint.h>`.
- Implicit runtime dependency: matching OpenVR runtime/driver implementing the exact interface version strings and ABI conventions.
- Language expectation: C++ (namespaces, virtual interfaces), but exported C linkage for factory functions.

### Integration role
- Functions as the canonical SDK contract for this source set under Proton VR client artifacts.
- Used by client code to:
  - initialize/shutdown VR runtime,
  - acquire typed interfaces,
  - poll events/poses,
  - submit eye textures to compositor,
  - manage overlays, settings, chaperone data, render models.
- In this repo context, it is likely a pinned historical API snapshot (`0.9.15`) for compatibility research and interface matching.

### Risks and sharp edges
- ABI fragility:
  - Struct packing/calling convention mismatches will break binary compatibility.
  - Changing union/struct definitions (notably `VREvent_Data_t`) is explicitly warned against.
- Version coupling:
  - Interface strings must match runtime; mismatches lead to `VRInitError_Init_InterfaceNotFound`/incompatible behavior.
- Platform-specific rendering assumptions:
  - `Texture_t::handle` semantics differ by API/backend; wrong interpretation can cause invalid texture/compositor errors.
- Event/property evolution:
  - Reserved vendor ranges and historical enum sets mean behavior may differ across runtimes/drivers.

### Study notes
- Read this header as an ABI spec, not implementation.
- Track each subsystem by interface boundary:
  - system/tracking (`IVRSystem`),
  - app lifecycle (`IVRApplications`),
  - config (`IVRSettings`),
  - play-area safety (`IVRChaperone*`),
  - frame pipeline (`IVRCompositor`),
  - UI overlays/notifications (`IVROverlay`, `IVRNotifications`),
  - device visuals (`IVRRenderModels`).
- For compatibility work, verify three things first: packing, interface version constants, and exported function signatures.

