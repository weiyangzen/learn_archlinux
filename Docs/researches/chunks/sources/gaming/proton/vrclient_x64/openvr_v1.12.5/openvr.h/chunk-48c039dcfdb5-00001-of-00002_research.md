## CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v1.12.5/openvr.h` (bytes 0–262144)

### Purpose
This chunk is the core OpenVR C++ ABI surface for SteamVR 1.12.5. It defines:
- Low-level VR types (poses, matrices, textures, events, handles).
- Cross-process/runtime ABI contracts (struct packing, enums, interface version strings).
- Main runtime interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).
- Settings keys and property/event namespaces used for driver/runtime/app interoperability.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1.12.5`.
- Interface version pins (critical for `VR_GetGenericInterface`):  
  `IVRSystem_021`, `IVRCompositor_026`, `IVROverlay_024`, `IVRInput_010`, etc.
- ABI/export macros: `VR_INTERFACE`, `VR_CALLTYPE`, platform-specific visibility/calling convention.
- Packing controls: global `#pragma pack(push, 8)` plus Linux/macOS compatibility `pack(4)` blocks for legacy structs.
- Core typed contracts:
  - Tracking/pose: `TrackedDevicePose_t`, `ETrackingUniverseOrigin`, `ETrackingResult`.
  - Graphics interop: `Texture_t`, `ETextureType`, `VRVulkanTextureData_t`, `D3D12TextureData_t`.
  - Event system: `EVREventType`, `VREvent_t`, `VREvent_Data_t` union.
  - Device properties: huge `ETrackedDeviceProperty` namespace + `ETrackedPropertyError`.
  - Input/action system: handles (`VRActionHandle_t`, etc.), `IVRInput`, skeletal/input data structs.
  - Settings schema keys: many `k_pch_*` section/key constants (SteamVR, camera, audio, power, dashboard, drivers, input).
- Runtime entry points/context:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`.
  - `COpenVRContext` lazy-caches interface pointers and invalidates on init-token change.

### Dependencies
- Standard: `<stdint.h>`, later `<string>`.
- Forward-declared graphics API types only (no hard include):
  - Vulkan: `VkInstance_T`, `VkDevice_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Strong runtime dependency on SteamVR/OpenVR loader semantics and exact interface version strings.

### Integration role
This header is the single binding contract between:
- VR applications (scene/overlay/background/utility),
- SteamVR runtime/compositor,
- device drivers and overlay/input subsystems,
- graphics backends (D3D11/12, OpenGL, Vulkan, Metal/IOSurface).

It is effectively the protocol layer for initialization, frame submission, tracking, events, overlays, input actions, screenshots, camera streams, and settings.

### Risks and pitfalls
- ABI fragility:
  - Changing struct layout/packing breaks binary compatibility.
  - Comments explicitly warn some structs/unions require manual sync with interop generators.
- Version mismatch risk:
  - Wrong `IVR*_*` string can return null/invalid interface.
- Platform-specific packing compatibility:
  - Linux/macOS `pack(4)` legacy blocks can cause subtle interop bugs if mirrored incorrectly.
- Lifetime/threading hazards:
  - Texture/resource lifetime expectations around `Submit`, tracked camera textures, mirror textures, overlay native handles.
  - `WaitGetPoses`/`SubmitExplicitTimingData` queue/thread constraints for Vulkan/D3D12.
- Deprecated APIs remain present:
  - Controller legacy paths and some mirror/event functionality can mislead new integrations.
- Very large enum/key spaces:
  - Easy to misuse wrong property key/type pairing or ignore error channels (`ETrackedPropertyError`, `EVRCompositorError`, etc.).

### Study notes
- Read by subsystem, not linearly:
  1. `vrtypes.h` fundamentals (math/types/texture/event/property primitives).
  2. `IVRSystem` + `IVRCompositor` for render loop contract.
  3. `IVROverlay` + `IVRInput` for UI/input architecture.
  4. `IVRSettings` keys for runtime behavior tuning.
- Track deprecated vs preferred APIs (legacy controller input vs action system).
- When implementing bindings, verify:
  - exact struct sizes/alignment,
  - union field coverage,
  - interface-version constants,
  - per-platform calling convention/export behavior.
- This chunk ends mid-`COpenVRContext::Clear()` assignment, so final tail definitions are incomplete in this partial view.
