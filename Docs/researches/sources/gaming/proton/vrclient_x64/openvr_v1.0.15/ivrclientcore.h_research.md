# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.15/ivrclientcore.h

Source group: `group-018257-3663da6be889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.15/ivrclientcore.h`

- **Purpose:** Defines the minimal `vrclient.dll` bootstrap interface `vr::IVRClientCore` used to initialize VR, fetch typed interfaces by version string, and tear down runtime state.
- **Important symbols/configuration:**
  - `IVRClientCore` virtual API: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, and error-to-string helpers.
  - Interface version pin: `IVRClientCore_Version = "IVRClientCore_003"`.
  - Relies on `EVRInitError` and `EVRApplicationType` from `openvr.h`.
- **Dependencies:** Direct include of `openvr.h`; ABI is C++ pure-virtual interface contract.
- **Integration role:** Acts as the first handshake surface between client code (or shim/wrapper code in Proton) and the runtime’s larger interface graph (e.g., `IVRSystem`, `IVRCompositor`).
- **Risks:**
  - Version mismatch between expected `"IVRClientCore_003"` and runtime export will break initialization.
  - `GetGenericInterface` is string/version driven; typo or stale version constant yields runtime failure paths.
  - Lifecycle misuse (`Cleanup` ordering, pointer lifetime after cleanup) can lead to invalid interface pointers.
- **Study notes:** Trace usage sites that call `GetGenericInterface` and confirm they check `EVRInitError`. This file is a thin ABI entrypoint, so most behavior is in runtime implementation, not here.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.15/openvr.h`

- **Purpose:** Monolithic, generated OpenVR SDK header (marked “Dynamically generated file. Do not modify directly”) containing type system, enums, interface declarations, version strings, and inline loader/context helpers.
- **Important symbols/configuration:**
  - **ABI/layout controls:** `#pragma pack(push, 8)` baseline with Linux/macOS compatibility re-packing to 4 for legacy structs (`VREvent_t`, `VRControllerState001_t`, render model structs).
  - **Platform linkage macros:** `VR_INTERFACE`, `VR_CALLTYPE`, visibility/export logic across Windows/GCC/Apple.
  - **Core runtime init API:** `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
  - **Interface version pins:** examples include `IVRSystem_019`, `IVRCompositor_022`, `IVROverlay_018`, `IVRInput_003`, etc.
  - **Global contract types:** math structs, texture transport structs, tracking/event/property enums, error enums, action/input handles.
  - **Context/cache wrapper:** `COpenVRContext` lazily fetches interfaces and invalidates cached pointers via `VR_GetInitToken`.
- **Dependencies:**
  - `<stdint.h>`.
  - Forward declarations for Vulkan and D3D12 types to avoid direct heavy includes.
  - Compile-time platform macros (`_WIN32`, `__linux__`, `__APPLE__`, compiler visibility attributes).
- **Integration role:**
  - Primary compile-time contract for apps/wrappers talking to SteamVR/OpenVR runtime.
  - In Proton context, this header anchors interface-versioned calls that a compatibility layer must satisfy exactly.
  - Centralizes many subsystems: system, compositor, overlays, applications, settings, chaperone, tracked camera, screenshots, resources, driver manager, input, IO buffer.
- **Risks:**
  - **ABI fragility:** packing/calling-convention mismatches cause silent memory corruption or bad event/pose decoding.
  - **Version drift:** hardcoded `IVR*_*` version strings must match runtime; incompatibility fails at runtime, not compile time.
  - **Ownership/lifetime traps:** many APIs return pointers/resources requiring explicit release or invalidated on `VR_Shutdown`.
  - **Threading assumptions:** `COpenVRContext` token-based cache invalidation is convenience logic, not explicit full synchronization guidance.
  - **Generated-file hazard:** local edits are brittle and likely overwritten/regenerated.
- **Study notes:**
  - Start from init flow: `VR_InitInternal2` -> token update -> `VR_IsInterfaceVersionValid(IVRSystem_Version)` -> `VRSystem()`.
  - Build an interface map of version constants used by this repository to detect potential runtime mismatch points early.
  - Treat struct packing blocks and event unions as high-priority review points for cross-platform compatibility debugging.

