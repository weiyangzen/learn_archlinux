# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.19/openvr.h

Source group: `group-018242-9bcb7699d576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/proton/vrclient_x64/openvr_v0.9.19/openvr.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/openvr_v0.9.19/openvr.h)

**Purpose**
- Monolithic generated OpenVR C++ API header (SDK-era `0.9.19`) defining ABI-stable types, enums, constants, and interface vtables used to talk to the VR runtime (`vrclient`/SteamVR).
- Provides both low-level exported entry points (`VR_InitInternal`, `VR_GetGenericInterface`, etc.) and high-level inline convenience accessors (`VRSystem()`, `VRCompositor()`, ...).

**Important symbols and configuration**
- ABI/packing controls: `#pragma pack(push,4)` on Linux/macOS, `push,8` elsewhere; critical for struct layout parity.
- Calling/export macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core shared types: `HmdMatrix34_t`, `HmdMatrix44_t`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`.
- Large enum surfaces: `EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, overlay/compositor/application/settings error enums.
- Interface version pins:
  - `IVRSystem_Version = "IVRSystem_012"`
  - `IVRCompositor_Version = "IVRCompositor_013"`
  - `IVROverlay_Version = "IVROverlay_011"`
  - plus `IVRApplications_005`, `IVRSettings_001`, `IVRRenderModels_005`, etc.
- Runtime context/cache: `COpenVRContext` caches interface pointers and invalidates on `VR_GetInitToken()` change.

**Dependencies**
- Direct include dependency is only `<stdint.h>`.
- Runtime dependency is external OpenVR/SteamVR implementation providing exported C symbols and interface factories.
- Graphics API interop assumes native handles for D3D/OpenGL via `Texture_t` and overlay/compositor texture calls.

**Integration role**
- Acts as the contract boundary between application/compat layer code and VR runtime.
- Central integration path:
  - `VR_Init(...)` -> version validation -> `VR_GetGenericInterface(...)` -> per-interface vtable usage.
- Encapsulates major VR subsystems in separate interfaces:
  - tracking/rendering (`IVRSystem`, `IVRCompositor`)
  - UI/overlay/input (`IVROverlay`, events)
  - environment/calibration (`IVRChaperone`, `IVRChaperoneSetup`)
  - app lifecycle/settings/models (`IVRApplications`, `IVRSettings`, `IVRRenderModels`).

**Risks**
- ABI fragility: incorrect packing/calling convention or mismatched interface version strings causes hard failures or subtle memory corruption.
- Version drift: this is an old OpenVR API surface; newer runtimes may require compatibility shims or different interface versions.
- Buffer-size hazards: many APIs are “caller-provided buffer + returned required size”; easy truncation/overflow mistakes if lengths are mishandled.
- Event union/layout sensitivity: comments explicitly warn some structs/unions require manual sync with other interop code.
- Context lifetime/threading: cached pointers are globally shared in static context with no locking visible here; concurrent init/shutdown/use can race.

**Study notes**
- First learn the init and interface-acquisition flow (`VR_Init`, `VR_IsInterfaceVersionValid`, `VR_GetGenericInterface`, `VR_Shutdown`).
- Then study the frame loop contract in `IVRCompositor`: `WaitGetPoses` -> render -> `Submit` (both eyes) -> optional `PostPresentHandoff`.
- Track device model:
  - enumerate by `TrackedDeviceIndex_t`
  - classify with `GetTrackedDeviceClass`
  - query properties via typed getters + `ETrackedPropertyError`.
- Event handling split:
  - global queue (`IVRSystem::PollNextEvent`)
  - overlay-specific queue (`IVROverlay::PollNextOverlayEvent`).
- Keep a quick reference of interface version constants; they are essential when debugging `InterfaceNotFound`/init failures.

