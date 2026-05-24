# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.17/openvr.h

Source group: `group-018240-fc0921c2d1ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.17/openvr.h`

**Purpose**
- Single generated C++ API header for OpenVR SDK `0.9.17`; defines ABI types, enums, interface vtables, and loader helpers used by VR clients.
- Serves as the contract between app-side code and runtime-provided `vrclient` interfaces (`VR_GetGenericInterface`, versioned interface strings).
- Marked “Dynamically generated file. Do not modify this file directly.”

**Important symbols / configuration**
- ABI/packing controls:
  - `#pragma pack(push, 4)` on Linux/macOS, `8` elsewhere.
  - `VR_INTERFACE` export/import visibility macro and `VR_CALLTYPE` calling convention.
- Core math/device types:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors, `TrackedDevicePose_t`, `Texture_t`.
- Major enums/constants:
  - Tracking/device/property/event/application/compositor/overlay error enums (`EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, etc.).
  - Device/array limits like `k_unMaxTrackedDeviceCount`, `k_unControllerStateAxisCount`.
- Primary interfaces + pinned versions:
  - `IVRSystem_011`, `IVRCompositor_012`, `IVROverlay_010`, `IVRRenderModels_004`, `IVRApplications_004`, `IVRSettings_001`, `IVRChaperone_003`, `IVRChaperoneSetup_005`, `IVRExtendedDisplay_001`, `IVRNotifications_002`.
- Loader/context helpers:
  - Global API entry points (`VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, etc.).
  - `COpenVRContext` caches interface pointers and refreshes by `VR_GetInitToken()`.

**Dependencies**
- Direct include: `<stdint.h>`.
- Relies on compiler/platform predefines (`_WIN32`, `__linux__`, `__APPLE__`, GCC visibility attributes).
- Runtime dependency on OpenVR client exports (`VR_InitInternal`, `VR_ShutdownInternal`, `VR_GetGenericInterface`).

**Integration role**
- Defines all interop boundaries needed by a Proton-side `vrclient_x64` shim or consumer: initialization, device tracking, compositor submission, overlays, render models, app lifecycle, and settings access.
- Interface version strings are the key compatibility handshake with runtime components.

**Risks / sharp edges**
- ABI fragility: packing, `bool` layout, calling convention, and enum sizes must match runtime exactly.
- Version lock: hardcoded interface versions may fail against incompatible runtimes (`VRInitError_Init_InterfaceNotFound` path).
- Buffer-management hazards in string/raw APIs (`GetString*`, overlay image/raw texture APIs) are caller-managed.
- Event/data coupling risk: `VREvent_Data_t` union requires coordinated updates (explicit note about `openvr_interop.cs.py`).
- Thread-safety is not explicit for `COpenVRContext` cache/token updates.
- Contains older/deprecated paths (e.g., `IVRExtendedDisplay` warns against production use).

**Study notes**
- Trace init flow first: `VR_Init` → token set → `VRSystem()` lookup by version.
- For runtime compatibility analysis, focus on interface version constants and `VR_IsInterfaceVersionValid`.
- For render loop behavior, study `IVRCompositor::WaitGetPoses` + `Submit` + timing (`Compositor_FrameTiming`).
- For device metadata/event handling, map `ETrackedDeviceProperty` and `EVREventType` to consuming code paths.
- Treat this file as API surface only; behavior/error semantics beyond comments require runtime/source implementation inspection.

