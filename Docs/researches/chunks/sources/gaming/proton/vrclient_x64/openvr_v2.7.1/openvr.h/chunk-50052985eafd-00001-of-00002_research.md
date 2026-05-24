## `openvr.h` (CHUNK: bytes 0–262144) — Research Notes

### Purpose
This chunk is the ABI-defining front half of Valve OpenVR 2.7.1 (`k_nSteamVRVersionMajor=2, Minor=7, Build=1`) used by Proton’s `vrclient_x64`. It defines core math/types, error/event/property enums, and major interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.) that apps use to talk to SteamVR runtime/drivers.

### Important symbols / configuration
- **Versioning & ABI**
  - Interface version strings (e.g., `IVRSystem_022`, `IVRCompositor_028`, `IVROverlay_028`, `IVRInput_010`) are the runtime binding keys.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Annotation macros for codegen/contracts: `VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.
- **Core data model**
  - Coordinate/math structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors.
  - Texture transport: `Texture_t`, `ETextureType`, `EColorSpace`, submit flags (`EVRSubmitFlags`), Vulkan/D3D12 payload structs.
  - Packed compatibility structs for Linux/macOS (`#pragma pack(push,4)` in selected legacy structs like `VREvent_t`, `VRControllerState001_t`, `RenderModel_t`).
- **High-cardinality enums**
  - `ETrackedDeviceProperty` (large numeric property namespace).
  - `EVREventType` (broad runtime/app/overlay/input/system event bus).
  - Initialization/runtime errors: `EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, etc.
- **Settings schema surface**
  - Large string-key registry under `IVRSettings` (`k_pch_SteamVR_*`, `k_pch_Camera_*`, `k_pch_audio_*`, etc.), effectively a stable configuration contract.

### Dependencies
- Direct include: `<stdint.h>`, later `<string>`.
- Forward-declared external graphics types to avoid hard include coupling:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, `VkPhysicalDevice_T`, `VkQueue_T`.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime dependency implied on SteamVR services/processes (`vrserver`, compositor, dashboard, drivers).

### Integration role
- Acts as the canonical C++ interface boundary between:
  - VR applications (scene/overlay/utility/openxr bridge types),
  - SteamVR runtime services/compositor,
  - device drivers/render-model/input/camera subsystems.
- In Proton context, this header anchors symbol/struct parity needed for Windows-targeted VR apps running on Linux.

### Risks / gotchas
- **ABI fragility:** packing/alignment and enum numeric values must not drift.
- **Deprecated APIs coexist:** legacy controller APIs alongside action-based `IVRInput`; easy to mix incorrectly.
- **Backend mismatch risks:** wrong `ETextureType`/GPU adapter selection causes `TextureIsOnWrongDevice`-class failures.
- **Threading/timing hazards:** compositor explicit timing APIs have strict queue/thread usage constraints.
- **Event/property sprawl:** easy to miss critical events/properties without a domain-specific filter.

### Study notes
- Treat this file as an **ABI spec**, not implementation.
- Build a map by subsystem: `System`, `Compositor`, `Overlay`, `Input`, `Settings`, `RenderModels`, `TrackedCamera`.
- Track interface version strings and struct packing points first; they are highest-impact for compatibility debugging.
- This chunk ends mid-definition of `IVRSpatialAnchors`; remaining API surface is in the next chunk.
