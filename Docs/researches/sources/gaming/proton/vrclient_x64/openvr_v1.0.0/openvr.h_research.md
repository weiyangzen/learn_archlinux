# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.0/openvr.h

Source group: `group-018250-de6935cc758a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.0/openvr.h`

### Purpose
Single generated OpenVR API surface for C++ clients: core math/types, enums, error codes, interface class contracts (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.), settings keys, and inline loader/context helpers (`VR_Init`, `VR_GetGenericInterface`, cached accessors).

### Important symbols / configuration
- ABI/platform macros:
  - `VR_INTERFACE`, `VR_CALLTYPE`
  - struct packing (`#pragma pack(push, 4|8)`) differs by platform/compiler path.
- Foundational VR types:
  - matrices/vectors/quaternions (`HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`)
  - `TrackedDevicePose_t`, `Texture_t`, `VRTextureBounds_t`, `VREvent_t`.
- Large enum domains:
  - tracking/device (`ETrackingResult`, `ETrackedDeviceClass`, `ETrackedDeviceProperty`)
  - runtime lifecycle/errors (`EVRInitError`, `EVRCompositorError`, `EVROverlayError`, etc.)
  - event taxonomy (`EVREventType`) and input (`EVRButtonId`, axis types).
- Interface version pins (string constants), e.g.:
  - `IVRSystem_Version = "IVRSystem_012"`
  - `IVRCompositor_Version = "IVRCompositor_015"`
  - similar for applications/settings/chaperone/overlay/render models/camera.
- Settings key namespace constants (`k_pch_SteamVR_*`, `k_pch_Lighthouse_*`, etc.) define canonical config keys.
- Inline context cache:
  - `COpenVRContext` + `VR_GetInitToken()` invalidation logic.
  - `VRSystem()/VRCompositor()/...` helpers lazily fetch interfaces.

### Dependencies
- Direct include: `<stdint.h>`.
- Runtime dependency on OpenVR loader/runtime via exported C functions:
  - `VR_InitInternal`, `VR_ShutdownInternal`, `VR_GetGenericInterface`, version validation.
- Graphics API interop assumptions for D3D/OpenGL handles and conventions.

### Integration role
- Acts as the ABI contract between app code and VR runtime/driver stack.
- Centralizes both low-level transport (function exports, interface versioning) and high-level domains:
  - tracking, compositor frame submit, overlays/dashboard, app lifecycle, chaperone bounds, camera stream, render models, notifications/settings.

### Risks
- ABI fragility: packing/alignment or calling-convention mismatch can corrupt structs/events.
- Version drift: wrong `IVR*_*Version` string yields interface fetch failure at runtime.
- Global context/thread safety: singleton-style cached pointers and token refresh are convenient but not obviously synchronized.
- Event/struct compatibility hazards:
  - `VREvent_Data_t` union changes require external interop updates (explicit comment references `openvr_interop.cs.py`).
- Resource-lifetime pitfalls:
  - many APIs require explicit free/release (`FreeRenderModel`, `FreeTexture`, `ReleaseNativeOverlayHandle`, camera service acquire/release).

### Study notes
- Best read in layers:
  1. `vrtypes` (math + core enums/constants),
  2. per-interface contracts and version strings,
  3. exported loader API,
  4. inline context/cache helpers.
- For bindings/reverse engineering, prioritize:
  - packed structs/unions,
  - enum numeric values,
  - interface version constants,
  - ownership rules in method comments.

