# Research: sources/gaming/proton/vrclient_x64/openvr_v1.6.10/ivrclientcore.h

Source group: `group-018282-d6cd19d7c657`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.6.10/ivrclientcore.h`

**Purpose**
- Defines the minimal `vr::IVRClientCore` abstract interface used to bootstrap and tear down the VR client layer (`vrclient.dll`), validate interface versions, and fetch typed interfaces generically.
- Acts as the top-level entrypoint contract before consumers bind to subsystem interfaces (system, compositor, overlay, input, etc.).

**Important symbols / configuration**
- `class IVRClientCore` methods:
  - `Init(EVRApplicationType, const char*)`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char*)`
  - `GetGenericInterface(const char*, EVRInitError*)`
  - `BIsHmdPresent()`
  - `GetEnglishStringForHmdError(EVRInitError)`
  - `GetIDForVRInitError(EVRInitError)`
- Interface version pin: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Direct include: `openvr.h`.
- Uses OpenVR enums/types (`EVRInitError`, `EVRApplicationType`) defined in `openvr.h`.

**Integration role**
- Serves as the dynamic interface broker for versioned OpenVR APIs.
- Consumer code can probe compatibility and load specific interface versions without static linking to every class symbol.

**Risks**
- Version mismatch risk if caller expects a different `IVRClientCore_*` revision.
- Generic `void*` return from `GetGenericInterface` shifts type-safety to callers.
- Lifecycle misuse (`Init`/`Cleanup`) can leave stale pointers to unloaded runtime interfaces.

**Study notes**
- Treat this header as ABI contract only; no behavior implementation is present.
- Use alongside `openvr.h` interface version constants to understand expected runtime negotiation.


## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.6.10/openvr.h`

**Purpose**
- Main generated OpenVR SDK header (`SteamVR 1.6.10`) defining ABI-stable types, enums, constants, and all major C++ interface contracts.
- Provides both low-level C API exports (`VR_INTERFACE` functions) and high-level C++ context helpers (`COpenVRContext`).

**Important symbols / configuration**
- Version constants:
  - `k_nSteamVRVersionMajor=1`, `Minor=6`, `Build=10`.
  - Per-interface version strings (examples): `IVRSystem_020`, `IVRCompositor_022`, `IVROverlay_019`, `IVRInput_007`, etc.
- Platform ABI controls:
  - Struct packing (`#pragma pack(push, 8)` with Linux/macOS compatibility `pack(4)` blocks for legacy ABI).
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core initialization path:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
  - `COpenVRContext` caches pointers and invalidates by init token changes.
- Major interface families present:
  - Runtime/system (`IVRSystem`, `IVRCompositor`, `IVRChaperone`, `IVRChaperoneSetup`)
  - UX overlays/dashboard/notifications (`IVROverlay`, `IVRNotifications`)
  - Assets/camera/screenshots/resources (`IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`)
  - App/config/input/driver/debug (`IVRApplications`, `IVRSettings`, `IVRInput`, `IVRDriverManager`, `IVRDebug`, `IVRIOBuffer`, `IVRSpatialAnchors`)
- Large enum surfaces for interoperability:
  - `EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, etc.

**Dependencies**
- Standard include: `<stdint.h>`.
- Forward declarations to avoid hard dependencies on Vulkan/D3D headers (`Vk*`, `ID3D12*`).
- Optional C++ std dependency for helper overloads (`<string>` in settings helper area).

**Integration role**
- Defines the complete compile-time contract for communicating with SteamVR/OpenVR runtime through versioned interfaces.
- Enables dynamic interface acquisition and cross-graphics-API texture submission (DX11/DX12/OpenGL/Vulkan/Metal abstractions).
- Likely used here as a vendored compatibility header set for Proton VR-facing components (inferred from repository path).

**Risks**
- ABI fragility:
  - Packing/calling convention must match exactly, especially on Linux/macOS legacy-packed structs.
- Version skew:
  - Interface version strings must match runtime exports; otherwise init/interface fetch fails.
- Deprecation drift:
  - Several legacy controller APIs are marked deprecated in favor of `IVRInput`.
- Event/property complexity:
  - Huge enum/property space increases chance of unsupported-path handling bugs if error codes are ignored.
- Lifetime/threading pitfalls:
  - Context-cached pointers become invalid after shutdown/token change.
  - Some compositor timing APIs require strict call ordering.

**Study notes**
- Treat as generated source-of-truth for this SDK version; avoid manual edits.
- For research, map usage around:
  - `VR_Init` + `VR_GetGenericInterface` acquisition flow,
  - interface version constants,
  - submitted texture types and compositor flags,
  - error/event handling paths (`EVRInitError`, `EVREventType`, `ETrackedPropertyError`).

