# Research: sources/gaming/proton/vrclient_x64/openvr_0.9.2/openvr.h

Source group: `group-018231-3b239cfe6054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_0.9.2/openvr.h`

### Purpose
Single generated C++ API header for **OpenVR 0.9.2**. It defines the wire-level ABI: VR math/types, enums, event payloads, interface vtables (`IVRSystem`, `IVRCompositor`, `IVRChaperone`, `IVROverlay`, `IVRRenderModels`), and exported entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, etc.).

### Important symbols and configuration
- ABI/packing control:
  - `#pragma pack(push, 4)` on Linux/macOS, `8` elsewhere.
  - Critical for struct layout compatibility across 32/64-bit builds.
- Core limits/constants:
  - `k_unMaxTrackedDeviceCount=16`, `k_unTrackedDeviceIndex_Hmd=0`, invalid index `0xFFFFFFFF`.
  - Property/event string size caps (`k_unTrackingStringSize`, `k_unMaxPropertyStringSize`).
- Versioned interfaces:
  - `IVRSystem_Version = "IVRSystem_004"`
  - `IVRChaperone_Version = "IVRChaperone_002"`
  - `IVRCompositor_Version = "IVRCompositor_006"`
  - `IVROverlay_Version = "IVROverlay_001"`
  - `IVRRenderModels_Version = "IVRRenderModels_001"`
- Export/call macros:
  - `VR_INTERFACE`, `VR_CALLTYPE` vary by platform/compiler.
- Annotation macros (`VR_OUT_*`, `VR_ARRAY_COUNT`, etc.):
  - Mostly metadata for bindings/tooling; not runtime behavior.

### Dependencies
- Direct include: `<stdint.h>`.
- Implicit runtime dependency on OpenVR/SteamVR client DLL/SO implementing these interfaces.
- API expects app-side graphics objects for D3D/OpenGL interop (`void*` handles).

### Integration role
- Acts as the contract layer between Proton-side VR client code and OpenVR runtime.
- Consumers call `VR_Init`, then fetch interfaces by version string or use direct return.
- All higher-level VR features (tracking, controller input, compositor submit/wait, overlays, render models) flow through these vtables and structs.

### Risks
- ABI fragility:
  - Any packing/calling convention mismatch can corrupt calls/data.
  - Interface version string mismatch breaks `VR_GetGenericInterface`.
- Legacy API surface (0.9.2):
  - Older enums/method sets may diverge from newer OpenVR/OpenXR expectations.
- Raw pointer/size APIs:
  - Buffer truncation and ownership hazards (`GetString*`, `DriverDebugRequest`, render model memory lifecycle).
- Event union coupling:
  - `VREvent_Data_t` comment explicitly warns interop files must be updated if changed.
- Platform-specific behavior:
  - Windows-only methods (`AttachToWindow`, D3D adapter helpers) and mixed backend assumptions.

### Study notes
- Start from lifecycle path: `VR_Init` -> `IVRSystem` -> pose/event/property loops.
- Track coordinate conventions carefully (right-handed, `-Z` forward, meters, seated vs standing origins).
- For rendering flow, focus on `IVRCompositor::WaitGetPoses` + `Submit` and hidden-area mesh optimization.
- For input/UX tooling, map `EVREventType`, controller state structs, and overlay event/input methods together.
- If auditing compatibility bugs, verify:
  - struct sizes/packing at compile time,
  - interface version constants used by caller,
  - correct cleanup (`FreeRenderModel`, `VR_Shutdown`).

