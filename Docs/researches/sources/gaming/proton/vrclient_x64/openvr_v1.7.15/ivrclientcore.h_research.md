# Research: sources/gaming/proton/vrclient_x64/openvr_v1.7.15/ivrclientcore.h

Source group: `group-018283-604b775a845f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.7.15/ivrclientcore.h`

- **Purpose**: Defines the minimal root client interface (`vr::IVRClientCore`) used to bootstrap and manage `vrclient.dll` lifecycle and dynamic interface lookup.
- **Important symbols/configuration**:
  - `class IVRClientCore` methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, and error-string helpers.
  - Interface version gate: `IVRClientCore_Version = "IVRClientCore_003"`.
- **Dependencies**: Includes `openvr.h` for `EVRInitError` and `EVRApplicationType`.
- **Integration role**: Serves as the top-level entrypoint layer that higher-level OpenVR interfaces depend on. Callers initialize once, fetch versioned interfaces by string, then teardown.
- **Risks**:
  - Strict ABI/version-string coupling (`..._003`); mismatch causes runtime interface failure.
  - Lifecycle misuse (`GetGenericInterface` before `Init`, stale pointers after `Cleanup`) can cause invalid access.
- **Study notes**:
  - Treat this as the “interface broker” for all other OpenVR components.
  - Track where `GetGenericInterface` is called in repo to map actual runtime surface used by Proton.

---

### FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.7.15/openvr.h`

- **Purpose**: Monolithic, generated OpenVR SDK header (SteamVR `1.7.15`) defining ABI types, enums, constants, interface classes, C API entrypoints, and lightweight C++ context wrappers.
- **Important symbols/configuration**:
  - Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1/7/15`.
  - ABI/export macros: `VR_INTERFACE`, `VR_CALLTYPE`, platform visibility and calling convention handling.
  - Packing rules: multiple `#pragma pack(push, 8)` plus Linux/macOS compatibility `pack(4)` blocks for legacy struct layout.
  - Core handles/types: `TrackedDeviceIndex_t`, `PropertyContainerHandle_t`, `VRActionHandle_t`, `VROverlayHandle_t`, `TrackedCameraHandle_t`, etc.
  - Large enums driving behavior/contracts: `EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, `EVRCompositorError`, `EVROverlayError`, etc.
  - Versioned interfaces (examples): `IVRSystem_020`, `IVRCompositor_022`, `IVROverlay_020`, `IVRInput_007`, etc.
  - Global API entrypoints: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, etc.
  - `COpenVRContext`: lazy cached interface fetchers keyed by `VR_GetInitToken`.
- **Dependencies**:
  - Standard: `<stdint.h>`, `<string>`.
  - Forward-declared graphics APIs to avoid heavy includes: Vulkan (`Vk*` types), D3D12 (`ID3D12Resource`, `ID3D12CommandQueue`).
- **Integration role**:
  - Primary contract between app/runtime/driver boundaries in OpenVR.
  - Enables dynamic interface negotiation by version string and unifies cross-platform binary compatibility expectations.
  - In Proton context, likely used as the canonical SDK surface for vrclient compatibility shims/wrappers.
- **Risks**:
  - **ABI fragility**: struct packing, union layout (`VREvent_Data_t`), and calling conventions must match runtime exactly.
  - **Version drift**: hardcoded interface strings (`IVRSystem_020`, etc.) can silently break against different runtime builds.
  - **Deprecated paths**: legacy controller APIs coexist with `IVRInput`; mixed usage can introduce behavioral inconsistencies.
  - **Generated file caution**: direct edits are high-risk and likely overwritten/regenerated.
- **Study notes**:
  - For behavior tracing, start from `VR_Init` -> `VR_GetGenericInterface` -> specific interface vtable usage.
  - Map which interface versions this repo actually requests; that reveals effective compatibility target.
  - Pay special attention to platform-specific packing blocks and comments requiring manual sync with interop generators (`openvr_interop.cs.py`, `openvr_api_flat.h.py`).

