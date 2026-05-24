## `openvr.h` (chunk `ad7de3763886-00001-of-00002`, bytes `0-262144`)

**Purpose**
- Generated C++ API surface for OpenVR/SteamVR (`k_nSteamVRVersion* = 2.0.10`), defining ABI-stable types, enums, structs, constants, and interface vtables.
- Serves as the contract between VR runtime, apps, drivers, compositor, overlays, input, camera, and tooling.

**Important symbols and configuration**
- Core math/pose types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`, `VRBoneTransform_t`.
- Texture/compositor path: `Texture_t`, `VRTextureBounds_t`, `VRTextureWithPose*`, `VRVulkanTextureData_t`, `D3D12TextureData_t`, `EVRSubmitFlags`.
- Large protocol enums:
  - Device/property/state/event: `ETrackedDeviceProperty`, `ETrackedPropertyError`, `EVREventType`, `EVRState`, `ETrackingUniverseOrigin`.
  - Error domains: `EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, `EVRTrackedCameraError`, etc.
- Interface version pins (runtime dispatch keys), e.g.:
  - `IVRSystem_Version = "IVRSystem_022"`
  - `IVRCompositor_Version = "IVRCompositor_027"`
  - `IVROverlay_Version = "IVROverlay_027"`
  - `IVRInput_Version = "IVRInput_010"`
- ABI/platform controls:
  - `#pragma pack(push, 8)` with Linux/macOS compatibility repacking to 4 for legacy structs.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Annotation macros for codegen/static tooling: `VR_OUT_*`, `VR_ARRAY_COUNT`, etc.

**Dependencies**
- Direct include: `<stdint.h>`, `<string>` (later section).
- Forward-declared external APIs to avoid hard includes:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Implicit dependency on SteamVR runtime implementing matching interface versions.

**Integration role**
- This header is the canonical API definition likely mirrored by Proton/vrclient shims.
- Numeric enum/property/event IDs and struct layouts are integration-critical for IPC/shared-memory/event decoding.
- Comments explicitly note interop coupling (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) when certain unions/structs change.

**Risks**
- ABI fragility: packing, bool/struct layout, and platform-specific alignment must match exactly.
- Version mismatch risk: interface string/version drift causes runtime binding failures.
- Deprecated-but-present APIs (legacy controller paths, mirror-window paths, etc.) can mislead new integrations.
- Huge enum spaces increase risk of silent wrong-ID handling if code hardcodes stale values.
- This chunk ends mid-`IVRDebug` comment/function docs; analysis is partial by file.

**Study notes**
- Read in layers: `public_vrtypes`/`vrtypes` (data ABI) → subsystem interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).
- Treat all `*_Version` constants as hard compatibility gates.
- Pay special attention to:
  - event payload union `VREvent_Data_t` vs `EVREventType`,
  - texture type/submit flag combinations,
  - tracking-origin semantics (`Seated`, `Standing`, `RawAndUncalibrated`),
  - Linux/macOS mis-pack compatibility blocks.
