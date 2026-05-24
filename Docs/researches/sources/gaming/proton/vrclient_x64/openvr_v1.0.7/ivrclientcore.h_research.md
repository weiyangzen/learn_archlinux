# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.7/ivrclientcore.h

Source group: `group-018266-ed7fd29ea276`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.7/ivrclientcore.h`

- **Purpose:** Defines the minimal core client bootstrap interface `vr::IVRClientCore` used to initialize/shutdown OpenVR client access and fetch versioned interfaces from `vrclient.dll`.
- **Important symbols/config:**
  - `IVRClientCore` methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers.
  - Version gate constant: `IVRClientCore_Version = "IVRClientCore_002"`.
- **Dependencies:** Directly includes `openvr.h`; relies on `EVRInitError` and `EVRApplicationType` enums defined there.
- **Integration role:** Acts as the ABI boundary for dynamic interface discovery. Other interfaces (system/compositor/overlay/etc.) are not directly created here; they are requested by version string through `GetGenericInterface`.
- **Risks:**
  - Version-string mismatch (`..._002`) causes hard init/interface failures.
  - Returned interface pointers are lifecycle-bound to init/shutdown; stale pointer use after `Cleanup` is unsafe.
  - Error text/symbol APIs can differ from local headers, so callers must handle unknown/new error codes robustly.
- **Study notes:** Treat this as the root of compatibility negotiation; when debugging startup failures, check interface version string validity before deeper subsystem analysis.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.7/openvr.h`

- **Purpose:** Monolithic generated OpenVR SDK header (v1.0.7-era) defining ABI types, enums, interface classes, version strings, and inline bootstrap/context helpers.
- **Important symbols/config:**
  - Core math/pose/types: `HmdMatrix*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureBounds_t`.
  - Global enums/constants for device classes, events, properties, errors (`EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, etc.).
  - Interface version contracts (examples): `IVRSystem_Version = "IVRSystem_015"`, `IVRCompositor_Version = "IVRCompositor_020"`, `IVROverlay_Version = "IVROverlay_016"`.
  - ABI/packing controls: `#pragma pack(push,8)` plus Linux/macOS compatibility `pack(4)` blocks for legacy structs.
  - Cross-platform linkage macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Inline runtime access layer: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `COpenVRContext`, token invalidation via `VR_GetInitToken`.
- **Dependencies:**
  - Standard integer types (`<stdint.h>`).
  - Forward-declared graphics handles (Vulkan, D3D12) to avoid hard include coupling.
  - Runtime-provided exported functions (`VR_InitInternal`, `VR_ShutdownInternal`, generic interface loader).
- **Integration role:** This is the contract Proton-side code compiles against for vrclient interop. Runtime binding is dynamic and version-string based, allowing per-interface lazy fetch through `COpenVRContext`.
- **Risks:**
  - **ABI fragility:** struct packing/alignment must match runtime exactly; changing compiler settings or struct definitions breaks binary compatibility.
  - **Header/runtime skew:** compiled interface version strings may not exist in target runtime, yielding init/interface-not-found errors.
  - **Lifecycle hazards:** cached pointers in `COpenVRContext` are invalid after shutdown or token change.
  - **Platform/API misuse:** wrong texture type/adapter/extension assumptions lead to compositor submit failures.
  - **Large surface area:** many enums/events/properties are easy to misuse without strict error handling and bounds checks.
- **Study notes:**
  - Focus first on `VR_Init` flow + interface version constants, then the specific interfaces your code path uses (`IVRSystem`, `IVRCompositor`, `IVROverlay`).
  - For bug hunts, map failures to explicit error enums in this header before tracing implementation.
  - Treat this file as generated API spec; avoid manual edits and prefer versioned upgrades/replacements.

