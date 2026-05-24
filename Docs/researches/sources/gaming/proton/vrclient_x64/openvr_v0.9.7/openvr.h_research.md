# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.7/openvr.h

Source group: `group-018247-7b3029facfc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v0.9.7/openvr.h`

**Purpose**
- Monolithic generated OpenVR C++ API header (v0.9.7-era) defining ABI, data types, enums, and interface vtables used by VR client/runtime integration.
- Acts as the contract between app-side code and runtime-provided implementations (`vrclient`/SteamVR-facing layer).

**Important symbols and configuration**
- ABI/packing controls:
  - `#pragma pack(push, 4)` on Linux/macOS and `#pragma pack(push, 8)` elsewhere.
  - `VR_INTERFACE` export/import macro and `VR_CALLTYPE` (`__cdecl` on Windows).
- Core constants/types:
  - Device limits: `k_unMaxTrackedDeviceCount`, invalid handles/indices, string size limits.
  - Math/pose primitives: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `TrackedDevicePose_t`.
- Major enums:
  - Tracking and device model: `TrackedDeviceClass`, `TrackingUniverseOrigin`, `TrackedDeviceProperty`, `TrackedPropertyError`.
  - Runtime/system states/events: `EVREventType`, `EVRButtonId`, `HmdError`, `VROverlayError`, `VRCompositorError`.
- Interface version pins:
  - `IVRSystem_Version = "IVRSystem_005"`, `IVRCompositor_007`, `IVROverlay_003`, etc.
- Main interfaces:
  - `IVRSystem`, `IVRChaperone`, `IVRCompositor`, `IVRNotifications`, `IVROverlay`, `IVRRenderModels`.
- Global entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, typed accessors like `VRSystem()`, `VRCompositor()`.

**Dependencies**
- Direct include dependency is minimal (`<stdint.h>`), but effectively depends on runtime DLL/SO implementing exact interface versions.
- API is tightly coupled to SteamVR/OpenVR runtime semantics (tracking, compositor, overlays, chaperone, render models).

**Integration role**
- Central boundary header for Proton-side VR interop: callers compile against these structs/vtables; runtime resolves implementations dynamically.
- `VR_GetGenericInterface` + version strings are the compatibility handshake mechanism.
- Defines event/property/control surfaces used across rendering, input, overlays, and tracking pipelines.

**Risks**
- ABI fragility:
  - Struct packing/alignment must match exactly across compiler/arch; mismatch can corrupt calls/data.
- Version skew:
  - Hardcoded interface version strings can fail against newer/older runtimes.
- Legacy surface:
  - `IVRControlPanel` is forward-declared but implementation block is `#if 0`; potential confusion/dead API expectations.
- Unsafe C-style buffers:
  - Many APIs rely on caller-provided raw buffers and size contracts; truncation/under-sizing risks.
- Large enum/property spaces:
  - Mis-typed property reads return default values; silent failure possible without checking `TrackedPropertyError`.

**Study notes**
- Read this header as ABI spec first, not business logic.
- Focus learning order:
  1. Lifecycle (`VR_Init`/`VR_Shutdown`) and interface acquisition.
  2. Pose/event loop (`GetDeviceToAbsoluteTrackingPose`, `PollNextEvent*`, compositor `WaitGetPoses`/`Submit`).
  3. Overlay/render-model subsystems.
- While auditing call sites, verify:
  - Correct interface version strings.
  - Correct buffer size/error handling paths.
  - Proper handling of `TrackingUniverseOrigin` and device index validity.

