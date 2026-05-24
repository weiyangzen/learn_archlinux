# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.16/ivrclientcore.h

Source group: `group-018258-60c2c333be90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.16/ivrclientcore.h`

- **Purpose:** Defines the minimal root interface (`vr::IVRClientCore`) for lifecycle and interface discovery into `vrclient.dll` (init, cleanup, interface/version checks, generic interface retrieval, HMD presence probe, and init-error string/symbol lookup).
- **Important symbols/configuration:** `IVRClientCore`, methods `Init/Cleanup/GetGenericInterface/IsInterfaceVersionValid/BIsHmdPresent`, and version tag `IVRClientCore_Version = "IVRClientCore_003"`.
- **Dependencies:** Directly includes `openvr.h`; uses `EVRInitError` and `EVRApplicationType` from that header.
- **Integration role:** This is the bootstrap contract before using higher-level interfaces (`IVRSystem`, `IVRCompositor`, etc.). It enables runtime interface negotiation by versioned string.
- **Risks:** ABI/version mismatch if caller requests wrong interface string; incorrect lifecycle handling (missing `Cleanup`) can leave runtime state dirty; `GetGenericInterface` requires strict type/version discipline.
- **Study notes:** Treat this file as the “entrypoint contract” and `openvr.h` as the “full surface area”; memorize version-string gating flow and error-path behavior first.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.16/openvr.h`

- **Purpose:** Monolithic generated OpenVR SDK header (v1.0.16-era) defining core math/types, enums, event payloads, all major interface classes, version constants, and C-style exported loader functions.
- **Important symbols/configuration:**  
  - API/ABI macros: `_OPENVR_API`, `VR_INTERFACE`, `VR_CALLTYPE`, `VR_CLANG_ATTR` + `VR_OUT_*` annotations.  
  - Core enums/types: `EVRInitError`, `EVRApplicationType`, `ETextureType`, `ETrackingUniverseOrigin`, `TrackedDevicePose_t`, `VREvent_t`, `Texture_t`.  
  - Interface version pins: e.g., `IVRSystem_Version`, `IVRCompositor_Version`, `IVROverlay_Version`, etc.  
  - Loader/context layer: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`, `COpenVRContext`.
- **Dependencies:** Uses `<stdint.h>` and `<string>`; forward-declares Vulkan (`Vk*`) and D3D12 (`ID3D12*`) types to avoid hard includes; heavy internal dependency graph across interface blocks in this same file.
- **Integration role:** Central contract between client app and SteamVR runtime: all subsystem access (`System`, `Compositor`, `Overlay`, `Input`, `Settings`, `Applications`, `RenderModels`, `TrackedCamera`, `SpatialAnchors`, etc.) is acquired via versioned `VR_GetGenericInterface`.
- **Risks:**  
  - ABI fragility: multiple `#pragma pack` boundaries and Linux/macOS compatibility packing for legacy structs.  
  - Binding drift risk: comments explicitly require manual sync of unions with `openvr_interop.cs.py`/`openvr_api_flat.h.py`.  
  - Runtime mismatch: interface-version strings must match runtime exactly; otherwise init/interface lookup failures.  
  - Deprecated paths still present (`GetControllerState`, old controller-role APIs), easy to misuse versus newer `IVRInput`.
- **Study notes:**  
  - Read in layers: (1) base types/enums, (2) `IVRSystem` + compositor/event loop, (3) overlays/input/render models, (4) init/context wrappers.  
  - Track which structs are “data-plane” (pose/event/texture) versus “control-plane” (interfaces + init).  
  - For portability/debugging, prioritize understanding packing guards, texture-type-specific paths (D3D/OpenGL/Vulkan/Metal), and error-enum families.

