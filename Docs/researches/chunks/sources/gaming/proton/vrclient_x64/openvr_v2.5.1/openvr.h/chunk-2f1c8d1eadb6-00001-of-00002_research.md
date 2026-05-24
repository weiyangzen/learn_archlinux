## `sources/gaming/proton/vrclient_x64/openvr_v2.5.1/openvr.h` (chunk 1/2)

### Purpose
Auto-generated OpenVR C++ API surface for SteamVR **2.5.1**. This chunk defines core ABI types, constants, enums, event payloads, and major interfaces used by VR apps/drivers/runtime IPC boundaries.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 2/5/1`.
- ABI/packing/calls:
  - frequent `#pragma pack(push, 8)` and Linux/macOS compatibility `#pragma pack(push, 4)` blocks.
  - `VR_INTERFACE`, `VR_CALLTYPE` macros for export/calling convention portability.
- Core math/data structs: `HmdMatrix*`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureWithPose/Depth`.
- Large ID enums that act as stable protocol values:
  - `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, `EVROverlayError`, `EVRCompositorError`, etc.
- Event transport:
  - `VREvent_Data_t` union + `VREvent_t` envelope.
- Interface version strings (contract pins), e.g.:
  - `IVRSystem_022`, `IVRCompositor_028`, `IVROverlay_027`, `IVRInput_010`, etc.
- Settings key namespace constants (`k_pch_*`) for SteamVR/OpenXR/drivers/audio/power/dashboard/etc.

### Dependencies
- Standard: `<stdint.h>`, later `<string>`.
- Forward-declared graphics APIs to avoid heavy includes:
  - Vulkan (`Vk*`), D3D12 (`ID3D12Resource`, `ID3D12CommandQueue`).
- Relies on C++ inheritance/virtual interfaces; no implementation here.

### Integration role
Acts as the canonical binary/API contract between:
- client apps (scene, overlay, utility),
- SteamVR runtime/compositor,
- drivers and tools (input, overlays, tracked camera, screenshots, resources, IO buffers, spatial anchors).
In this repo context, it is reference material for Proton/VR client compatibility and interface/version matching.

### Risks and sharp edges
- ABI fragility: packing differences and platform-specific struct layout are critical.
- Enum numeric stability matters; changing values breaks cross-process protocol compatibility.
- Union/interop warning appears explicitly (`VREvent_Data_t` changes require manual sync with interop generators).
- Many legacy/deprecated paths coexist with newer systems (`IVRInput` replacing legacy controller APIs), easy to misuse.
- Texture submission paths are API/backend-specific; wrong `ETextureType`/device pairing causes compositor errors.

### Study notes
- Treat this as **spec**, not implementation.
- For practical tracing:
  1. Start with `IVRSystem` + `IVRCompositor` frame loop (`WaitGetPoses` → `Submit`).
  2. Map events via `EVREventType` + `VREvent_Data_t`.
  3. For UI/tooling, follow `IVROverlay`, `IVRApplications`, `IVRSettings`.
  4. Always verify interface version strings against the runtime.
- Chunk ends mid-`IVRSpatialAnchors` declaration; remaining API surface is in chunk 2.
