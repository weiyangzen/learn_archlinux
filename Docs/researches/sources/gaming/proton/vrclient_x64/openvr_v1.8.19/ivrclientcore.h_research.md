# Research: sources/gaming/proton/vrclient_x64/openvr_v1.8.19/ivrclientcore.h

Source group: `group-018284-d16c5b39de43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.8.19/ivrclientcore.h`

- **Purpose**: Defines `vr::IVRClientCore`, the minimal bootstrap/lifecycle interface for `vrclient.dll` (init, shutdown, interface lookup, runtime error text).
- **Important symbols/config**:
  - `class IVRClientCore` methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers.
  - `IVRClientCore_Version = "IVRClientCore_003"` is the ABI/version gate for this interface.
- **Dependencies**:
  - Includes `openvr.h`; relies on `EVRInitError`, `EVRApplicationType`.
- **Integration role**:
  - Acts as the root dynamic-entry contract used to obtain all other OpenVR interfaces by name/version.
  - Supports pre-init probing (`BIsHmdPresent`) and compatibility checks (`IsInterfaceVersionValid`) before full startup.
- **Risks**:
  - Strict version coupling: wrong `*_Version` string leads to interface acquisition failure.
  - Lifetime safety: pointers from `GetGenericInterface` are invalid after `Cleanup`.
  - Error handling is mandatory; many calls return `EVRInitError` rather than throwing.
- **Study notes**:
  - Understand this file first when tracing how Proton/SteamVR loads VR interfaces.
  - Cross-reference with `VR_GetGenericInterface` and context caching in `openvr.h`.

---

## `sources/gaming/proton/vrclient_x64/openvr_v1.8.19/openvr.h`

- **Purpose**: Monolithic OpenVR 1.8.19 API/ABI header defining core data types, enums, constants, interface classes, C entry points, and inline context helpers.
- **Important symbols/config**:
  - Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1/8/19`.
  - Platform ABI macros: `VR_INTERFACE`, `VR_CALLTYPE`, conditional export/import behavior.
  - Interface version strings (examples): `IVRSystem_021`, `IVRCompositor_022`, `IVROverlay_021`, `IVRInput_007`.
  - Runtime entry points/helpers: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsHmdPresent`, `VR_GetInitToken`.
  - `COpenVRContext` lazy-caches interface pointers and invalidates on init-token change.
  - Large enum/config surfaces: `EVRInitError`, `ETrackedDeviceProperty`, `EVREventType`, `EVROverlayError`, settings keys (`k_pch_*`), etc.
- **Dependencies**:
  - `stdint.h`; forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) to avoid hard SDK includes.
  - C++ standard string used by `CVRSettingHelper`.
  - ABI packing directives (`#pragma pack`) with Linux/macOS compatibility exceptions for legacy mis-packed structs.
- **Integration role**:
  - Primary contract between app/compat layer and SteamVR runtime across system, compositor, overlay, input, tracking camera, resources, settings, drivers, debug, anchors.
  - Enables both C-style dynamic loading and C++ interface-style usage.
  - Centralizes cross-platform calling/visibility conventions needed by Proton-side bindings.
- **Risks**:
  - **ABI fragility**: packing differences and struct layout comments indicate historical compatibility traps.
  - **Version mismatch**: interface version strings must match runtime exactly.
  - **Deprecated paths**: many controller/input APIs are deprecated in favor of `IVRInput`; mixing old/new input can cause behavioral confusion.
  - **Threading/sync hazards**: compositor timing/Vulkan explicit timing APIs require strict call ordering.
  - **Interop drift risk**: comments note manual sync requirements with generated interop files when unions/structs change.
- **Study notes**:
  - Start with lifecycle path: `VR_Init` → `VR_GetGenericInterface` → `COpenVRContext` accessors.
  - For runtime behavior, prioritize `IVRSystem`, `IVRCompositor`, `IVRInput`, `IVROverlay`.
  - Treat enum/property blocks as protocol dictionaries (IDs/keys/events) rather than business logic.
  - When auditing bugs, check three axes first: interface version, struct packing, and tracking origin assumptions (`Seated/Standing/Raw`).

