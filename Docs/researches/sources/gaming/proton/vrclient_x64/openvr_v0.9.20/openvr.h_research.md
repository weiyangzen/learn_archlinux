# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.20/openvr.h

Source group: `group-018243-af3a49ee2ea0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.20/openvr.h`

### Purpose
Single generated C++ API header for OpenVR SDK `0.9.20` (Valve), defining ABI-stable types, enums, constants, and pure-virtual interfaces used by VR runtime clients. It is the contract layer between app code (or Proton bridge code) and SteamVR/OpenVR runtime DLL/SO.

### Important symbols and configuration
- ABI/layout controls:
  - Platform-dependent `#pragma pack(push, 4|8)` to keep struct layout consistent across 32/64-bit and OSes.
  - Export/calling macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core math and pose types:
  - `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternion/color, `TrackedDevicePose_t`.
- Global identity/constants:
  - `TrackedDeviceIndex_t`, `k_unMaxTrackedDeviceCount`, `k_unTrackedDeviceIndex_Hmd`, `k_unTrackedDeviceIndexInvalid`.
- High-volume enum surfaces:
  - Tracking/device/property/event/application/compositor/overlay/render-model error and state enums (e.g., `EVRInitError`, `EVREventType`, `EVROverlayError`, `EVRCompositorError`).
- Main interface classes + version strings:
  - `IVRSystem` (`IVRSystem_012`)
  - `IVRApplications` (`..._005`)
  - `IVRSettings` (`..._001`)
  - `IVRChaperone` (`..._003`)
  - `IVRChaperoneSetup` (`..._005`)
  - `IVRCompositor` (`..._014`)
  - `IVRNotifications` (`..._002`)
  - `IVROverlay` (`..._011`)
  - `IVRRenderModels` (`..._005`)
  - `IVRExtendedDisplay` (`..._001`)
- Runtime entry points/helpers:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, etc.
  - `COpenVRContext` lazy-caches interface pointers and invalidates via init token.

### Dependencies
- Direct: `<stdint.h>`.
- Implicit runtime dependency: OpenVR client library symbols (`VR_InitInternal`, `VR_ShutdownInternal`, exported `VR_*` functions).
- Consumer dependency: C++ compiler/ABI compatibility with exact struct packing and virtual interface layout.

### Integration role
- Acts as the central API boundary for VR in this tree (`proton/vrclient_x64/...`), likely consumed by compatibility/runtime glue.
- Provides both low-level extern API calls and high-level interface accessors through `COpenVRContext`.
- Version-string-based interface retrieval (`VR_GetGenericInterface`) is the primary compatibility mechanism.

### Risks
- ABI fragility:
  - Any packing/calling-convention mismatch can corrupt data across DLL boundary.
- Version skew:
  - Hardcoded interface version strings (e.g., `IVRSystem_012`) fail on incompatible runtimes.
- Generated file warning:
  - Manual edits are unsafe and likely overwritten.
- Event/property surface complexity:
  - Large enum/property spaces increase risk of incomplete handling and silent fallback behavior.
- Potential thread-safety concern:
  - `COpenVRContext` static storage and lazy initialization are simple but not explicitly synchronized in this header.

### Study notes
- Prioritize understanding call flow:
  1. `VR_Init` / token setup
  2. `VR_GetGenericInterface` + `*_Version`
  3. `IVRSystem` pose/device/event loop
  4. `IVRCompositor::WaitGetPoses` + `Submit`
- Treat this as API spec, not implementation.
- When auditing callers, verify:
  - Correct struct sizes (`uncbVREvent`, `m_nSize` patterns),
  - Correct tracking origin (`Seated/Standing/Raw`),
  - Error enum checks instead of assuming success.

