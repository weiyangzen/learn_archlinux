# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.18/openvr.h

Source group: `group-018241-71c43cefd3ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.18/openvr.h`

- **Purpose**
  - Monolithic, generated OpenVR C++ API header (Valve, SDK-era `0.9.18`) defining ABI types, enums, interface vtables, and init/shutdown entrypoints for VR runtime access.
  - Acts as the contract between app-side/client code and `vrclient` runtime interfaces.

- **Important symbols / configuration**
  - **Core math + tracking types:** `HmdMatrix34_t`, `HmdMatrix44_t`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`.
  - **ABI controls:** platform-dependent `#pragma pack(push, 4|8)`, `VR_INTERFACE`, `VR_CALLTYPE`.
  - **Runtime lifecycle:** `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`.
  - **Primary interface classes:** `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRRenderModels`, `IVRChaperone`, `IVRChaperoneSetup`, `IVRSettings`, `IVRApplications`, `IVRNotifications`, `IVRExtendedDisplay`.
  - **Version pins:** string constants like `IVRSystem_Version = "IVRSystem_011"` and similar per interface.
  - **Large enum surfaces:** device properties (`ETrackedDeviceProperty`), events (`EVREventType`), init errors (`EVRInitError`), overlay/compositor/render-model errors.

- **Dependencies**
  - Direct include dependency is minimal: `<stdint.h>`.
  - Runtime dependency is substantial: expects compatible OpenVR runtime exports (`VR_InitInternal`, `VR_GetGenericInterface`, etc.).
  - Graphics interop is abstracted via opaque/native handles (`void*` textures), with conventions for DirectX/OpenGL.

- **Integration role**
  - Defines the ABI boundary likely used by Proton-side VR client compatibility code under `vrclient_x64`.
  - `COpenVRContext` provides lazy interface retrieval + token-based invalidation, centralizing interface pointer caching for module-level callers (`VRSystem()`, `VRCompositor()`, etc.).

- **Risks / pitfalls**
  - **ABI fragility:** struct packing, bool sizes, calling conventions, and union layout (`VREvent_Data_t`) must match exactly across compilers/platforms.
  - **Version lock:** hardcoded interface version strings can fail against newer/older runtimes.
  - **Thread/lifetime assumptions:** cached interface pointers invalid after `VR_Shutdown`; token mismatch handling is critical.
  - **Legacy API surface:** old SDK semantics may differ from newer OpenVR/OpenXR expectations.

- **Study notes**
  - Read in layers: `vrtypes` (data ABI) → `IVRSystem` (device/events/properties) → compositor/overlay/render-model interfaces → global init/context helpers.
  - For compatibility work, prioritize verifying: interface version strings, packing pragmas, and exported symbol names first.

