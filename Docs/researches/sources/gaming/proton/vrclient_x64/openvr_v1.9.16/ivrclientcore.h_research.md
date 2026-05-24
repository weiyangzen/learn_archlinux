# Research: sources/gaming/proton/vrclient_x64/openvr_v1.9.16/ivrclientcore.h

Source group: `group-018285-08737d4caf7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.9.16/ivrclientcore.h`

- **Purpose:** Defines `vr::IVRClientCore`, the minimal lifecycle and interface-dispatch contract for `vrclient.dll` consumers.
- **Important symbols/configuration:**
  - `class IVRClientCore` with core methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers.
  - `IVRClientCore_Version = "IVRClientCore_003"` is the ABI/version gate for this interface.
- **Dependencies:** Directly includes `openvr.h`; uses `EVRApplicationType` and `EVRInitError` from that header.
- **Integration role:** Acts as the root factory/control surface; clients initialize once, query specific versioned interfaces, and shut down cleanly before unloading.
- **Risks:**
  - Version mismatch (`IsInterfaceVersionValid`/`GetGenericInterface`) can produce null/invalid interface pointers.
  - Incorrect init/cleanup ordering can leave runtime state inconsistent.
  - `GetGenericInterface` returns `void*`; type safety is caller-enforced.
- **Study notes:** Treat this as the dynamic entry point boundary; map each method to the inline helpers in `openvr.h` (`VR_Init`, `VR_GetGenericInterface`, `VR_Shutdown`) to understand real call flow.

## `sources/gaming/proton/vrclient_x64/openvr_v1.9.16/openvr.h`

- **Purpose:** Generated OpenVR SDK umbrella header (SteamVR `1.9.16`) containing types, enums, ABI macros, interface classes, version strings, and inline loader/context helpers.
- **Important symbols/configuration:**
  - **Version constants:** `k_nSteamVRVersionMajor/Minor/Build = 1/9/16`.
  - **ABI/platform controls:** `#pragma pack(push,8)` baseline; special Linux/macOS `pack(4)` compatibility blocks for legacy structs; `VR_INTERFACE`, `VR_CALLTYPE`.
  - **Core lifecycle/dispatch APIs:** `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
  - **Context cache:** `COpenVRContext` lazily fetches versioned interfaces and invalidates cache via `VR_GetInitToken`.
  - **High-value interface version pins:** `IVRSystem_021`, `IVRCompositor_024`, `IVROverlay_022`, `IVRInput_007`, etc.
  - **Large enum/config surface:** tracking/device/property IDs, event IDs, init/compositor/overlay/input/camera errors, SteamVR settings key strings.
- **Dependencies:**
  - Standard: `<stdint.h>`, `<string>` (for `CVRSettingHelper` overloads).
  - Graphics interop via forward declarations (`Vk*`, `ID3D12*`) to avoid hard SDK includes.
  - Runtime dependency on `vrclient`/SteamVR implementation for all virtual interface bodies.
- **Integration role:** This is the contract layer Proton-side code compiles against; runtime binds concrete implementations by requested interface version strings, enabling cross-version negotiation and multi-API rendering interop (D3D/OpenGL/Vulkan/Metal).
- **Risks:**
  - **ABI fragility:** packing/alignment mismatches across compilers/platforms can corrupt event/controller/render-model structs.
  - **Version skew:** wrong `*_Version` string or stale SDK against newer runtime can fail interface acquisition.
  - **Threading/lifecycle hazards:** cached interface pointers become invalid after shutdown/token change; callers must respect init-token invalidation.
  - **Deprecated paths:** legacy controller APIs coexist with `IVRInput`; mixing can cause behavioral confusion.
  - **Huge settings/event surface:** easy to hardcode brittle assumptions (property IDs, event semantics).
- **Study notes:**
  - Start from `VR_Init` + `COpenVRContext` to understand how all interfaces are fetched.
  - Track one vertical path (e.g., `IVRSystem` pose → `IVRCompositor::Submit`) before reading full enum catalogs.
  - Pay special attention to struct packing comments and “must manually update interop” notes; they indicate serialization/interop hot spots.

