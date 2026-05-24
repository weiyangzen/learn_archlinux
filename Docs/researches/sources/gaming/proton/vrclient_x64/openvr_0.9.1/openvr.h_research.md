# Research: sources/gaming/proton/vrclient_x64/openvr_0.9.1/openvr.h

Source group: `group-018229-96c3b0c78242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_0.9.1/openvr.h`

### Purpose
Single generated C++ API header for OpenVR 0.9.1. It defines core VR math/types, device/property/event enums, major runtime interfaces (`IVRSystem`, `IVRChaperone`, `IVRCompositor`), and C ABI entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, etc.) used by clients to talk to the VR runtime.

### Important symbols and configuration
- ABI/layout control:
  - Platform-dependent packing: `#pragma pack(push, 4)` on Linux/macOS, `8` elsewhere.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Clang annotation macros (`VR_OUT_*`, `VR_ARRAY_COUNT`, etc.) for metadata/static tooling.
- Core constants/types:
  - `k_unMaxTrackedDeviceCount = 16`, `k_unTrackedDeviceIndex_Hmd = 0`, invalid index `0xFFFFFFFF`.
  - Coordinate conventions: right-handed, `+Y up`, `-Z forward`, meters.
  - Fundamental structs: `HmdMatrix34_t`, `HmdMatrix44_t`, `TrackedDevicePose_t`, `VREvent_t`, `VRControllerState_t`, `RenderModel_t`.
- Key enums:
  - Tracking/render: `HmdTrackingResult`, `TrackingUniverseOrigin`, `GraphicsAPIConvention`.
  - Device/property model: `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
  - Input/events: `EVREventType`, `EVRButtonId`, `EVRControllerAxisType`, `EVRMouseButton`.
  - Startup errors: `HmdError`.
- Interface version pins:
  - `IVRSystem_Version = "IVRSystem_003"`
  - `IVRChaperone_Version = "IVRChaperone_002"`
  - `IVRCompositor_Version = "IVRCompositor_005"`

### Dependencies
- Direct include: `<stdint.h>`.
- External/runtime dependencies implied by API:
  - SteamVR/OpenVR runtime DLL/SO availability.
  - Graphics backend objects passed as `void*` (`D3D*`, OpenGL context/texture handles).
  - Consumers must match interface version strings and struct packing exactly.

### Integration role
Acts as the contract boundary between Proton/game-side VR client code and the VR runtime:
- Initialization/lifecycle via C exports (`VR_Init`/`VR_Shutdown`).
- Runtime capability access via interface retrieval and virtual method dispatch.
- Encodes event polling, pose acquisition, controller input/haptics, render model loading, compositor submission, and chaperone bounds access.

### Risks / gotchas
- ABI fragility:
  - Wrong packing/alignment or compiler settings can corrupt cross-boundary data.
  - Version-string mismatch causes interface acquisition failures.
- Legacy API snapshot:
  - File is OpenVR `0.9.1`; newer runtimes may expose behavioral differences or missing newer features.
- Untyped graphics handles (`void*`):
  - Easy to pass incompatible device/context types; failures may surface late.
- Event/union coupling:
  - `VREvent_Data_t` interpretation must match `eventType`; misread leads to undefined behavior.
- Ownership/lifetime:
  - `LoadRenderModel` requires explicit `FreeRenderModel`; pointers invalid after `VR_Shutdown`.

### Study notes
- Read call flow as:
  1. `VR_IsHmdPresent` (optional precheck)
  2. `VR_Init`
  3. `VR_GetGenericInterface` / direct `IVRSystem*`
  4. per-frame: poses/events/controller/compositor submit
  5. `VR_Shutdown`
- Track `TrackingUniverseOrigin` carefully; seated/standing/raw frames are not interchangeable.
- Property APIs are type-specific; always inspect `TrackedPropertyError` for robust diagnostics.
- This header is “generated; do not modify,” so compatibility work should happen in wrappers/adapters, not by editing this API file.

