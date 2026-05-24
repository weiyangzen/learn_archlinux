# Research: sources/gaming/proton/vrclient_x64/openvr_0.9.3/openvr.h

Source group: `group-018232-79c0f1c966d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_0.9.3/openvr.h`

### Purpose
Primary C++ API header for OpenVR 0.9.3 (Valve), defining ABI-level types, enums, interface classes, and exported entry points (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, etc.) used by VR client apps to talk to SteamVR/runtime components.

### Important symbols and configuration
- Core math/pose types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion_t`, `TrackedDevicePose_t`.
- Device/event model:
  - Device identity/properties: `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
  - Event system: `EVREventType`, `VREvent_t`, `VREvent_Data_t` union.
  - Controller state/input: `EVRButtonId`, `EVRControllerAxisType`, `VRControllerState_t`.
- Major interfaces and pinned version strings:
  - `IVRSystem` (`"IVRSystem_005"`)
  - `IVRChaperone` (`"IVRChaperone_002"`)
  - `IVRCompositor` (`"IVRCompositor_007"`)
  - `IVROverlay` (`"IVROverlay_002"`)
  - `IVRRenderModels` (`"IVRRenderModels_001"`)
- ABI macros:
  - Packing: `#pragma pack(push,4)` on Linux/macOS vs `push,8` elsewhere.
  - Link/export/callconv: `VR_INTERFACE`, `VR_CALLTYPE`.
- Annotation macros (`VR_OUT_*`, `VR_ARRAY_COUNT`) hint intended buffer semantics; mostly metadata, not runtime checks.

### Dependencies
- Direct include: `<stdint.h>`.
- Compile-time platform/compiler macros (`_WIN32`, `__linux__`, `__APPLE__`, GCC/Clang visibility).
- Runtime dependency on OpenVR/SteamVR shared libraries and matching interface versions.

### Integration role
- Acts as the contract boundary between application code and VR runtime.
- Applications initialize once (`VR_Init`), retrieve subsystem interfaces, poll events/poses, submit eye textures, manage overlays/render models, then shutdown.
- This file is self-contained for consumer-side API usage (types + interfaces + entry points).

### Risks / caveats
- ABI fragility: struct packing, enum values, and interface version strings must match runtime exactly.
- Version age: interfaces are explicitly old (`*_00x`); newer runtimes may require compatibility paths or return interface/version errors.
- Lifetime ownership:
  - Interface pointers invalid after `VR_Shutdown`.
  - `IVRRenderModels` model data must be released via `FreeRenderModel`.
- Buffer-size pitfalls: many APIs require caller-managed buffers and return needed lengths; truncation/too-small errors are common.
- Mixed graphics conventions (`API_DirectX` vs `API_OpenGL`) and coordinate conventions can cause subtle rendering/tracking bugs if misapplied.

### Study notes
- Read in this order for onboarding: global types/enums -> `IVRSystem` -> `IVRCompositor` -> `IVROverlay`.
- Build a quick symbol map of “query” APIs (`Get*Property`, `Get*NameFromEnum`) vs “stateful” APIs (`Submit`, `SetTrackingSpace`, overlay mutators).
- Treat comments about coordinate systems, pose origins (`TrackingUniverse*`), and timing (`WaitGetPoses`, `GetTimeSinceLastVsync`) as correctness-critical.

