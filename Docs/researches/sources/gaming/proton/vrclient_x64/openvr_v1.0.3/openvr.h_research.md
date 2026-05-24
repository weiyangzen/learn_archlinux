# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.3/openvr.h

Source group: `group-018261-32e26627e5c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.3/openvr.h`

**Purpose**
- Generated OpenVR C++ API header defining the ABI contract between VR apps and the runtime (`vrclient`/SteamVR).
- Centralizes core math/pose types, event/property enums, interface vtables, and init/shutdown entrypoints.

**Important symbols/configuration**
- ABI/packing: platform-dependent `#pragma pack(push, 4|8)` and `VR_CALLTYPE`/`VR_INTERFACE` macros are critical for binary compatibility.
- Core types: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`.
- Large enum surfaces: `EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, overlay/compositor/render-model/camera/screenshot errors.
- Interface version pins: e.g. `IVRSystem_Version = "IVRSystem_012"`, `IVRCompositor_016`, `IVROverlay_013`, etc.
- Runtime API entrypoints: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsHmdPresent`, `VR_GetInitToken`.
- Context cache: `COpenVRContext` lazily resolves and caches interface pointers, invalidated by init token changes.

**Dependencies**
- Standard integer types via `<stdint.h>`.
- Forward-declared Vulkan handles (`VkDevice_T`, `VkInstance_T`, etc.) to avoid hard dependency on Vulkan headers.
- External runtime dependency on OpenVR/SteamVR implementation providing matching interface versions.

**Integration role**
- Acts as the stable boundary for Proton/VR client interop: code compiles against these declarations and binds at runtime through `VR_GetGenericInterface`.
- Encodes multi-subsystem access: system, compositor, overlays, chaperone, settings, applications, render models, tracked camera, screenshots, resources.

**Risks**
- Version mismatch risk: wrong `IVR*_*` string causes runtime interface lookup failures.
- ABI fragility: changing packing/calling conventions or struct layouts breaks binary compatibility.
- Event/union coupling risk: `VREvent_Data_t` layout must stay synchronized with external interop code (explicit warning in file).
- Property/event assumptions can age poorly across runtime versions; callers must handle unsupported/unknown values robustly.

**Study notes**
- Read in layers: `vrtypes` and enums first, then `IVRSystem`, then specialized interfaces.
- Track all `*_Version` constants and map where each interface is acquired in `COpenVRContext`.
- For bug triage, focus on init flow (`VR_Init` + `VR_IsInterfaceVersionValid`) and compositor submit/pose paths first.

