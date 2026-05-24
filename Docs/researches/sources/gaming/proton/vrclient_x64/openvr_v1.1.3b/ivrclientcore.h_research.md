# Research: sources/gaming/proton/vrclient_x64/openvr_v1.1.3b/ivrclientcore.h

Source group: `group-018269-c365b92c01af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.1.3b/ivrclientcore.h`

- **Purpose:** Defines the minimal client-runtime control interface `vr::IVRClientCore` used to initialize, query, and tear down `vrclient.dll` access.
- **Important symbols/configuration:**  
  `IVRClientCore::Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers; interface ABI tag `IVRClientCore_Version = "IVRClientCore_003"`.
- **Dependencies:** Includes `openvr.h` for shared enums/types (`EVRInitError`, `EVRApplicationType`).
- **Integration role:** Acts as the bootstrap gateway for all other OpenVR interfaces; consumers first validate/init, then fetch typed interfaces by versioned name.
- **Risks:** ABI/version mismatch if `IVRClientCore_Version` or downstream interface version strings diverge from runtime; `void*` from `GetGenericInterface` is unsafe without strict version checks; lifecycle misuse (`Cleanup` ordering) can invalidate cached pointers.
- **Study notes:** Treat this as the top-level contract for loader behavior; map each method to the inline helpers in `openvr.h` (`VR_Init`, `VR_GetGenericInterface`, `VR_Shutdown`) to understand real call flow.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.1.3b/openvr.h`

- **Purpose:** Monolithic, generated OpenVR SDK header (SteamVR 1.1.3 build 3) defining core math/types, error enums, constants, interface classes, C ABI exports, and inline context helpers.
- **Important symbols/configuration:**  
  `k_nSteamVRVersionMajor/Minor/Build`; platform ABI macros `VR_INTERFACE`, `VR_CALLTYPE`; many interface version tags (for example `IVRSystem_Version`, `IVRCompositor_Version`); struct packing controls (`#pragma pack(push,8)` plus Linux/macOS compatibility `pack(4)` blocks); init/shutdown functions (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`); cached context `COpenVRContext`.
- **Dependencies:** `stdint.h`, optional `std::string` (settings helper), forward declarations for Vulkan (`Vk*`) and D3D12 types; no hard include of Vulkan/D3D headers to keep compile coupling low.
- **Integration role:** Canonical shared contract between app/compat layer and SteamVR runtime, spanning subsystems: system/tracking, compositor, overlays, input/actions, render models, settings/apps, tracked camera, screenshots, resources, driver manager, IO buffer, spatial anchors.
- **Risks:**  
  ABI fragility from packing/calling convention mismatches across platforms; interface version string mismatch causes runtime failures; many deprecated paths (legacy controller APIs) can conflict with modern `IVRInput`; manual sync warnings in comments (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) indicate codegen coupling hazards; large enum/property surfaces increase compatibility risk when runtime/header drift.
- **Study notes:**  
  Read in layers: (1) base types/enums/errors, (2) `IVRSystem` + `IVRCompositor` frame loop, (3) `IVRInput` action model, (4) overlay/render model aux systems, (5) bottom inline init/context cache flow. Track every `*_Version` constant because runtime binding depends on exact strings.

