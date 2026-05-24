# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.8/ivrclientcore.h

Source group: `group-018267-9b6f519ee785`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.8/ivrclientcore.h`

- **Purpose**: Defines the minimal core client ABI (`vr::IVRClientCore`) used to initialize/shutdown `vrclient` and fetch versioned interfaces dynamically.
- **Important symbols/configuration**:
  - `class IVRClientCore` methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string helpers.
  - `IVRClientCore_Version = "IVRClientCore_002"`: hard ABI contract string for runtime interface lookup.
  - Depends on `openvr.h` types, especially `EVRInitError` and `EVRApplicationType`.
- **Dependencies**:
  - Compile-time: `openvr.h`.
  - Runtime: `vrclient.dll`/OpenVR runtime implementing the exact interface version.
- **Integration role**:
  - Entry-point-style bridge for consumers that need version-safe acquisition of all other OpenVR interfaces.
  - Sits above concrete subsystems (system/compositor/overlay/etc.) and below app-facing wrappers.
- **Risks**:
  - Interface version mismatch (`_002` vs runtime-provided version) causes init/interface failure.
  - Returned pointers from `GetGenericInterface` are untyped `void*`; caller-side cast/version mismatch can cause UB.
  - Lifecycle misuse (`Cleanup` timing, stale pointers post-shutdown) can break clients.
- **Study notes**:
  - Track this as the ABI root: init/app type selection + generic interface dispatch.
  - Cross-reference with `openvr.h` inline `VR_Init`/`VR_GetGenericInterface` flow to understand how higher-level helpers wrap this core interface.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.8/openvr.h`

- **Purpose**: Monolithic generated OpenVR SDK header defining core math/types, enums, events, all major interface classes, version strings, and inline loader/context helpers.
- **Important symbols/configuration**:
  - **ABI/macros**: `VR_INTERFACE`, `VR_CALLTYPE`, `#pragma pack` handling, Linux/macOS compatibility repacking blocks.
  - **Core data model**: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, tracking/device/property enums.
  - **Error/event spaces**: `EVRInitError`, `EVREventType`, tracked property/application/compositor/overlay/render-model/camera/screenshot error enums.
  - **Interface version constants**: e.g. `IVRSystem_Version = "IVRSystem_016"`, `IVRCompositor_Version = "IVRCompositor_020"`, etc.
  - **Interfaces**: `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`, `IVRCompositor`, `IVROverlay`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, etc.
  - **Init/context helpers**: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `COpenVRContext`, token-based cache invalidation via `VR_GetInitToken`.
- **Dependencies**:
  - `stdint.h`.
  - Forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) to avoid heavy includes.
  - Runtime linkage to OpenVR/vrclient exports (`VR_InitInternal`, `VR_ShutdownInternal`, interface fetch functions).
- **Integration role**:
  - Canonical contract layer between app/proxy code (here under Proton source tree) and OpenVR runtime.
  - Enables dynamic, versioned interface binding rather than static class instantiation.
  - Exposes cross-subsystem primitives reused by all interface families.
- **Risks**:
  - **ABI fragility**: packing/alignment differences across platforms can corrupt struct/event interchange.
  - **Version drift**: interface strings must match runtime exactly; otherwise calls fail at init/interface retrieval.
  - **Interop maintenance hazards**: file explicitly warns certain unions/structs require manual updates in external interop generators.
  - **Lifetime hazards**: pointers cached in `COpenVRContext` become invalid after shutdown/token change.
  - **Large enum surface**: vendor/private ranges and deprecated values increase edge-case handling burden.
- **Study notes**:
  - Read in this order: ABI macros/packing -> core types/enums -> `IVRSystem` + `IVRCompositor` -> overlay/render-model/app/settings -> bottom `VR_Init`/`COpenVRContext`.
  - Build a quick map of `IVR*_*Version` constants; these are key for runtime compatibility debugging.
  - For Proton-related investigation, prioritize init path, texture submission types, and compositor/overlay interfaces where platform translation issues usually surface.

