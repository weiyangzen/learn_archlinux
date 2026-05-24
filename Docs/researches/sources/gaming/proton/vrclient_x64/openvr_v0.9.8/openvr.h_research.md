# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.8/openvr.h

Source group: `group-018248-b6fc9e8f3bbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.8/openvr.h`

**Purpose**
- Monolithic OpenVR C++ API header (versioned around `v0.9.8`) defining core VR runtime types, enums, interfaces, and global entry points.
- Serves as ABI contract between client apps (or compatibility layers like Proton/Wine-side VR client code) and the VR runtime (`vrclient`/SteamVR).

**Important symbols / configuration**
- ABI/layout controls:
  - `#pragma pack(push, 4)` on Linux/macOS, `pack(8)` elsewhere to normalize cross-arch struct layouts.
  - `VR_INTERFACE` and `VR_CALLTYPE` macros define export/import visibility and calling convention.
- Core math/tracking types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion_t`, `TrackedDevicePose_t`.
- Device/event/property enums: `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`, `EVREventType`, `EVRButtonId`, `HmdError`, etc.
- Version-pinned interfaces:
  - `IVRSystem_Version = "IVRSystem_005"`
  - `IVRApplications_001`, `IVRChaperone_002`, `IVRCompositor_007`, `IVROverlay_004`, `IVRRenderModels_001`, `IVRNotifications_001`
- Entry points: `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, and typed getters (`VRSystem()`, `VRCompositor()`, etc.).

**Dependencies**
- Only direct include is `<stdint.h>`.
- Relies on platform/compiler macros (`_WIN32`, `__linux__`, `__APPLE__`, GCC/Clang visibility attributes).
- Runtime dependency is external OpenVR/SteamVR implementation providing concrete vtable objects for declared interfaces.

**Integration role**
- Defines the boundary used by higher-level VR client code to:
  - Initialize runtime and fetch interface pointers.
  - Query HMD/display/tracking state.
  - Submit frames via compositor.
  - Manage overlays, chaperone bounds, render models, app metadata, notifications.
- In Proton context, this header is the schema for interop/shims and must match runtime-exposed ABI exactly.

**Risks / sharp edges**
- ABI fragility:
  - Packing, bool size/alignment, and calling convention mismatches can corrupt calls/struct reads.
  - `VREvent_Data_t` union changes require synchronized interop updates (explicit note in file).
- Version lock:
  - Hardcoded interface version strings mean runtime/header skew can break `VR_GetGenericInterface`.
- Legacy surface:
  - Old API revision (`0.9.8`) may differ materially from modern OpenVR/OpenXR expectations.
- Unsafe pointer APIs:
  - Many `void*` texture/raw buffer interfaces and caller-sized output buffers are error-prone.
- Incomplete/dead interface:
  - `IVRControlPanel` mostly `#if 0`-disabled; declarations remain, implementation expectations unclear.

**Study notes**
- Treat this file as generated, authoritative ABI spec; do not edit manually.
- For reverse-engineering/integration, prioritize:
  1. Interface version constants and getter flow (`VR_Init` -> `VR_GetGenericInterface`).
  2. Packed struct layouts used across process/module boundaries.
  3. Event/pose/controller data paths (`PollNextEvent*`, `WaitGetPoses`, `GetControllerState*`).
- Validate assumptions against the exact runtime binary version before making compatibility changes.

