## `sources/gaming/proton/vrclient_x64/openvr_v2.12.14/openvr.h` (Chunk 1/2)

### Purpose
Generated OpenVR public ABI header (SteamVR `2.12.14`) defining cross-process data layouts, enums, and interface vtables used by VR apps/drivers/compositor/overlay services. This chunk is the first half of the file and stops mid-`IVRInput`.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build`.
- Core math/pose/data types: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, `VRTextureWithPose/Depth*`.
- Platform ABI controls:
  - `#pragma pack(push, 8)` broadly; Linux/macOS compatibility exceptions with `pack(4)` for legacy structs (`VREvent_t`, `VRControllerState001_t`, `RenderModel_*`).
  - `VR_INTERFACE`, `VR_CALLTYPE` export/callconv macros by platform/compiler.
- Large enum spaces central to runtime protocol:
  - Device/property/event/error universes: `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, `ETrackedPropertyError`, `EVRCompositorError`, etc.
  - Rendering/input/config enums: `ETextureType`, `EVRSubmitFlags`, `EVRApplicationType`, `VROverlayFlags`, skeletal/input enums.
- Interface version pins (string-based contract), e.g.:
  - `IVRSystem_023`, `IVRCompositor_029`, `IVROverlay_028`, `IVRInput` section (partial in this chunk).
- Settings key namespace constants (`k_pch_*`) for SteamVR, drivers, audio, dashboard, input, etc.

### Dependencies
- Direct includes: `<stdint.h>`, optional `<string>` unless `OPENVR_NO_STL`.
- Forward-declared external graphics APIs:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime/tooling coupling hints:
  - Comments requiring manual sync with `openvr_interop.cs.py` and `openvr_api_flat.h.py` when certain unions change.

### Integration role
This header is the ABI backbone for Proton’s `vrclient_x64` OpenVR interop layer: app code queries interface versions, exchanges packed structs/enums, submits textures/poses/events, and interacts with compositor/overlays/input through these vtables.

### Risks / pitfalls
- ABI fragility:
  - Wrong packing/sizeof or call convention breaks IPC/interface calls.
  - Linux/macOS legacy `pack(4)` exceptions are easy to miss.
- Version mismatch:
  - Interface string mismatch (`IVR*_*`) can fail init or silently disable features.
- Deprecated paths still present:
  - Legacy controller APIs coexist with newer `IVRInput`; accidental use may reduce compatibility.
- Resource/threading hazards:
  - Explicit compositor timing and Vulkan queue access require strict call order.
  - Many APIs require paired release calls (`Free*`, `Release*`, texture handle releases).
- Enum/property sprawl:
  - Reserved/vendor ranges and very large enums increase parsing/mapping error risk in bindings.

### Study notes
- Learn in layers:
  1. Coordinate/pose/texture primitives.
  2. `IVRSystem` lifecycle + tracking + property/event polling.
  3. `IVRCompositor` frame loop (`WaitGetPoses` → submit flow).
  4. Overlays/render models/settings/input.
- Treat this header as protocol spec, not implementation.
- Because this is chunk 1/2, validate remaining `IVRInput` and later interfaces in chunk 2 before final conclusions on full API surface.
