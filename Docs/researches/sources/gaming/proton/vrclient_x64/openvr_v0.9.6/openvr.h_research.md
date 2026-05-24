# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.6/openvr.h

Source group: `group-018246-25d017b80fb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/openvr_v0.9.6/openvr.h`

**Purpose**  
Generated OpenVR C++ API header (v0.9.6-era interface set) defining ABI-stable types, enums, interface vtables, and exported entry points used by VR clients/runtime interop.

**Important symbols and configuration**  
- Core math/tracking structs: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `TrackedDevicePose_t`, `HiddenAreaMesh_t`, `VRTextureBounds_t`.
- Device/event model: `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`, `EVREventType`, `VREvent_t`, `VREvent_Data_t`.
- Controller model: `EVRButtonId`, `ButtonMaskFromId`, `VRControllerState_t`, `EVRControllerAxisType`.
- Major interfaces and version strings:
  - `IVRSystem` (`IVRSystem_Version = "IVRSystem_005"`)
  - `IVRChaperone` (`..._002`)
  - `IVRCompositor` (`..._007`)
  - `IVRNotifications` (`..._001`, marked not implemented)
  - `IVROverlay` (`..._003`)
  - `IVRRenderModels` (`..._001`)
- Global API exports: `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, and typed accessors (`VRSystem()`, `VRCompositor()`, etc.).
- ABI controls:
  - Platform-dependent packing: `#pragma pack(push,4)` on Linux/macOS, `push,8` otherwise.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Clang annotation macros (`VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.) for tooling/bindings.

**Dependencies**  
- Direct include: `<stdint.h>`.
- Implicit dependency on compiler/platform ABI behavior (packing, calling convention, symbol visibility).
- Runtime dependency on a compatible OpenVR/SteamVR client DLL/shared object implementing the declared interface versions.

**Integration role**  
- Acts as the canonical contract between game/app code and VR runtime in this repository path.
- Interface version strings are critical for `VR_GetGenericInterface` negotiation.
- Centralizes cross-subsystem contracts: tracking, compositor submission, overlays, chaperone bounds, render model loading, and event polling.

**Risks / compatibility concerns**  
- ABI fragility: incorrect struct packing/calling convention breaks interop silently.
- Version lock: mismatched `IVR*_*` strings can fail interface acquisition.
- Old API surface: `IVRNotifications` explicitly says “not yet implemented”; `IVRControlPanel` is effectively disabled via `#if 0` while still referenced by accessor declaration.
- Event/union evolution risk: comments note manual interop update requirements if `VREvent_Data_t` changes.
- Buffer sizing pitfalls: many APIs require caller-managed buffers and return required lengths/errors (`*_ArrayTooSmall`, truncation behavior).

**Study notes**  
- Trace startup path first: `VR_IsHmdPresent` -> `VR_Init` -> `VR_GetGenericInterface`/typed accessors.
- Build a quick symbol map by interface domain (`IVRSystem` for tracking/properties/events, `IVRCompositor` for frame loop, `IVROverlay` for UI surfaces).
- Pay close attention to constants shaping limits (`k_unMaxTrackedDeviceCount`, max string sizes, overlay count/key lengths).
- For bindings or shims, validate packed struct sizes and enum values against this exact header revision before runtime testing.

