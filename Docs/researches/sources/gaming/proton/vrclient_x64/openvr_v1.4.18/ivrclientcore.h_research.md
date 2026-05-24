# Research: sources/gaming/proton/vrclient_x64/openvr_v1.4.18/ivrclientcore.h

Source group: `group-018280-3f619eda2db6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.4.18/ivrclientcore.h`

- **Purpose**
  - Defines the minimal core client interface (`vr::IVRClientCore`) used to bootstrap and tear down `vrclient.dll` access.
  - Acts as a generic interface broker (`GetGenericInterface`) for all versioned OpenVR interfaces.

- **Important symbols / configuration**
  - `class IVRClientCore` with lifecycle + capability methods:
    - `Init(EVRApplicationType, const char*)`
    - `Cleanup()`
    - `IsInterfaceVersionValid(const char*)`
    - `GetGenericInterface(const char*, EVRInitError*)`
    - `BIsHmdPresent()`
    - `GetEnglishStringForHmdError(...)`
    - `GetIDForVRInitError(...)`
  - ABI identity string: `IVRClientCore_Version = "IVRClientCore_003"`.

- **Dependencies**
  - Includes `openvr.h` for `EVRInitError` and `EVRApplicationType`.

- **Integration role**
  - Entry-point contract between app-side loader/wrapper and runtime-side interface implementations.
  - Version string is the compatibility gate for obtaining this interface.

- **Risks**
  - Interface/version mismatch returns init/interface errors.
  - Incorrect `Init/Cleanup` sequencing can leave invalid pointers in consumers.
  - Error-string helpers may differ from compile-time headers, so callers must not hardcode assumptions.

- **Study notes**
  - Treat this as the runtime handshake boundary: initialize, query versioned interfaces, then route all feature calls through retrieved interfaces.


## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.4.18/openvr.h`

- **Purpose**
  - Monolithic, generated OpenVR SDK header (v1.4.18) defining API/ABI for runtime, compositor, input, overlays, tracking, settings, resources, and helper bootstrap wrappers.
  - Primary contract between applications and SteamVR/OpenVR runtime.

- **Important symbols / configuration**
  - SDK version constants: `k_nSteamVRVersionMajor=1`, `Minor=4`, `Build=18`.
  - Core types and math structs: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`, texture wrapper structs.
  - Extensive enums for runtime state/errors/events: `EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, `EVRCompositorError`, `EVRInputError`, etc.
  - Interface version strings (examples): `IVRSystem_019`, `IVRCompositor_022`, `IVROverlay_019`, `IVRInput_006`, etc.
  - Platform ABI/export controls:
    - `#pragma pack` blocks (including Linux/macOS compatibility 4-byte packing sections).
    - `VR_INTERFACE`, `VR_CALLTYPE` macros.
  - Runtime bootstrap and context:
    - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`.
    - `COpenVRContext` caches interface pointers and invalidates via `VR_GetInitToken`.
  - Configuration key namespace (settings constants): many `k_pch_*` section/key strings for SteamVR, drivers, camera, power, dashboard, input bindings, etc.

- **Dependencies**
  - Standard: `<stdint.h>`, `<string>`.
  - Forward-declared graphics APIs: Vulkan (`Vk*`), D3D12 (`ID3D12*`), plus OpenGL scalar aliases.
  - No direct heavy graphics headers included; avoids hard dependency at compile time.

- **Integration role**
  - Single-source API surface used by client code and runtime-loaded interfaces.
  - Enables dynamic interface retrieval by version string, allowing runtime/API decoupling.
  - Encodes cross-platform calling conventions and struct layout needed for binary compatibility.

- **Risks**
  - **ABI fragility**: packing/calling convention mismatches can corrupt data across DLL boundaries.
  - **Version drift**: interface string mismatch causes runtime acquisition failures.
  - **Lifecycle hazards**: pointers from `VR_GetGenericInterface` become invalid after `VR_Shutdown`.
  - **Deprecated pathways**: legacy controller APIs coexist with `IVRInput`; mixed usage can cause behavioral inconsistency.
  - **Buffer contracts**: many APIs require caller-sized buffers and return required size; easy source of truncation/overflow bugs if mishandled.
  - **Thread/timing sensitivity**: compositor APIs (`WaitGetPoses`, explicit timing mode) require strict frame-loop ordering.

- **Study notes**
  - Start from the init path: `VR_Init` -> interface-version validation -> `VRSystem()/...` accessors in `COpenVRContext`.
  - Map interface version constants to consumed subsystems in your codebase to detect compatibility assumptions.
  - Pay special attention to:
    - struct packing sections,
    - `EVRInitError` and event enums for diagnostics,
    - `IVRSettings` key constants if runtime behavior is config-driven,
    - explicit comments on deprecated vs current input/compositor flows.

