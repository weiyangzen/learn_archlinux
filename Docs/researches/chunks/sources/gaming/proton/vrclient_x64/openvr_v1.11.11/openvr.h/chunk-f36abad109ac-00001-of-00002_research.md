## `openvr.h` (chunk `0-262144`, partial file)

### Purpose
Generated OpenVR C++ API surface (SteamVR `1.11.11`) defining core ABI types, enums, interface classes, and loader/context helpers. This chunk is the primary contract between apps/drivers and the VR runtime.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1.11.11`.
- ABI/platform control:
  - `#pragma pack(push, 8)` globally; Linux/macOS compatibility re-pack blocks (`push,4`) for legacy structs.
  - `VR_INTERFACE` export/import visibility and `VR_CALLTYPE` calling convention.
  - Annotation macros (`VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.) for generated bindings/static tooling.
- Fundamental VR math and pose types: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`.
- Texture interop contracts:
  - `Texture_t`, `VRVulkanTextureData_t`, `D3D12TextureData_t`.
  - `ETextureType`, `EColorSpace`, `EVRSubmitFlags`.
- Large protocol enums:
  - Device/property/event domains (`ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, etc.).
  - Extensive settings keys (`k_pch_SteamVR_*`, driver/audio/camera/input sections).
- Interface version pins (examples):
  - `IVRSystem_021`, `IVRCompositor_026`, `IVROverlay_024`, `IVRInput_010`, etc.
- Interface classes included in this chunk:
  - `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`,
    `IVRCompositor`, `IVRHeadsetView`, `IVRNotifications`, `IVROverlay`, `IVROverlayView`,
    `IVRRenderModels`, `IVRExtendedDisplay`, `IVRTrackedCamera`, `IVRScreenshots`,
    `IVRResources`, `IVRDriverManager`, `IVRInput`, `IVRIOBuffer`, `IVRSpatialAnchors`, `IVRDebug`.
- Loader/context layer:
  - Global entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, token APIs).
  - `COpenVRContext` lazy interface cache keyed by `VR_GetInitToken()`.

### Dependencies
- Standard: `<stdint.h>`, `<string>`.
- Forward-declared graphics APIs only (no hard include):
  - Vulkan (`Vk*`), D3D12 (`ID3D12*`), plus OpenGL scalar aliases.
- Runtime dependency on dynamically loaded OpenVR/vrclient interfaces by version string.

### Integration role
This header is the ABI boundary for Proton/vrclient-side integration: it standardizes binary layout, interface version negotiation, event/property semantics, and cross-graphics texture submission rules used by compositor, overlay, input, camera, and application lifecycle components.

### Risks / gotchas
- ABI fragility: struct packing/order changes break compatibility; file explicitly warns about manual sync for interop generators (`openvr_interop.cs.py`, `openvr_api_flat.h.py`).
- Many APIs are version-string sensitive; wrong `IVR*_*` literal causes runtime interface fetch failure.
- Mixed legacy/new input paths (deprecated controller APIs still present) can cause inconsistent behavior if combined incorrectly.
- Buffer-size APIs commonly return required bytes including null terminator; misuse leads to truncation/errors.
- GPU handle lifetimes are strict (notably Vulkan/D3D12 submit data).
- Chunk ends mid-implementation (`VR_InitInt...`), so final inline init/shutdown wrapper details are incomplete in this view.

### Study notes
- Treat enums as protocol IDs, not local constants; preserve exact numeric values.
- When building bindings, prioritize packing/calling-convention tests across Linux/macOS/Windows.
- Cross-reference interface versions with runtime at startup and fail fast with `EVRInitError` diagnostics.

