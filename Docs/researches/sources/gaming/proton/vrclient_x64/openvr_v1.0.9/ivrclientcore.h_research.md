# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.9/ivrclientcore.h

Source group: `group-018268-39bdbc33de2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.9/ivrclientcore.h`

- **Purpose:** Defines `vr::IVRClientCore`, a minimal bootstrap/lifecycle interface for `vrclient.dll` (init, cleanup, interface lookup, HMD presence, error string/symbol helpers).
- **Important symbols/configuration:**  
  - Class: `IVRClientCore` with `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers.  
  - Version gate: `IVRClientCore_Version = "IVRClientCore_002"`.
- **Dependencies:** Includes `openvr.h`; directly depends on `EVRInitError` and `EVRApplicationType`.
- **Integration role:** Acts as the runtime-facing factory/entrypoint layer that higher-level OpenVR interface pointers are retrieved through.
- **Risks:**  
  - Strict version-string coupling (`_002`) can fail against different runtime builds.  
  - Lifecycle misuse (`Init`/`Cleanup` ordering) can invalidate retrieved interface pointers.  
  - Error translation helpers may differ from API DLL version (explicitly noted in comments).
- **Study notes:** Compare this interface with global OpenVR C entrypoints (`VR_Init`, `VR_GetGenericInterface`) to understand how client bootstrap is abstracted across versions.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.9/openvr.h`

- **Purpose:** Monolithic generated OpenVR SDK header for v1.0.9, defining ABI, enums/structs, interface classes, and global C-style entrypoints.
- **Important symbols/configuration:**  
  - Core math/tracking/rendering types (`HmdMatrix*`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`, etc.).  
  - Large enum space for init errors, events, device properties, overlay/compositor/camera/screenshot errors.  
  - Interface classes with version strings: `IVRSystem_016`, `IVRCompositor_020`, `IVROverlay_016`, `IVRApplications_006`, `IVRSettings_002`, `IVRRenderModels_005`, etc.  
  - Export/ABI macros: `VR_INTERFACE`, `VR_CALLTYPE`; annotation macros (`VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.).  
  - Global APIs and context: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `COpenVRContext` lazy interface cache with init-token invalidation.
- **Dependencies:**  
  - Only hard include is `<stdint.h>`.  
  - Forward declarations for Vulkan and D3D12 types avoid direct dependency on `vulkan.h`/`d3d12.h`.  
  - Platform-conditional symbol visibility and calling convention macros.
- **Integration role:** Primary binary contract between app/proton bridge and SteamVR runtime; all subsystem access is negotiated via interface version strings and `VR_GetGenericInterface`.
- **Risks:**  
  - **ABI fragility:** explicit packing (`#pragma pack`) and Linux/macOS compatibility re-pack blocks; struct layout mismatch is high-impact.  
  - **Version mismatch:** hardcoded interface-version strings can fail at runtime (`VRInitError_Init_InterfaceNotFound`).  
  - **Lifetime/ownership hazards:** many returned resources require paired release calls (`FreeRenderModel`, `ReleaseNativeOverlayHandle`, etc.).  
  - **Interop maintenance traps:** comments warn that some unions/structs require manual sync with external interop generators.  
  - **Behavioral constraints:** many methods are app-type/focus dependent (scene vs overlay vs utility), causing non-obvious runtime errors.
- **Study notes:**  
  - Read in layers: `vrtypes` -> `IVRSystem` -> compositor/overlay/application subsystems -> global init/context helpers.  
  - Build a quick map of interface version constants and their call sites to audit compatibility glue.  
  - Treat packing/calling-convention macros as first-class when auditing Proton shims or FFI bindings.

