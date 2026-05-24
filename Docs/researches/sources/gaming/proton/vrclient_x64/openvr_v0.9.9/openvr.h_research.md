# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.9/openvr.h

Source group: `group-018249-19f2798e2059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.9/openvr.h`

### Purpose
Generated OpenVR C++ header for API version set around `0.9.9`, defining the runtime ABI contract for VR client code: core math/types, enums, event payloads, interface classes (`IVRSystem`, `IVRCompositor`, etc.), and exported loader/accessor functions (`VR_Init`, `VR_GetGenericInterface`, `VRCompositor`, ...).

### Important symbols and configuration
- ABI/export macros:
  - `VR_INTERFACE` controls symbol visibility/import-export.
  - `VR_CALLTYPE` controls calling convention (`__cdecl` on Windows).
- Packing/ABI stability:
  - Multiple `#pragma pack(push, 4|8)` blocks keyed by platform to keep struct layouts stable across 32/64-bit builds.
- Core constants:
  - `k_unMaxTrackedDeviceCount = 16`, `k_unTrackedDeviceIndex_Hmd = 0`, invalid index `0xFFFFFFFF`.
- Interface version pins:
  - `IVRSystem_006`, `IVRCompositor_008`, `IVROverlay_005`, etc., used by `VR_GetGenericInterface`.
- Major API surface:
  - Tracking/poses (`TrackedDevicePose_t`, `TrackingUniverseOrigin`).
  - Device properties (`TrackedDeviceProperty`, `TrackedPropertyError`).
  - Events (`VREvent_t`, `VREvent_Data_t`, `EVREventType`).
  - Overlays, applications, settings, chaperone, notifications, render models.
- Runtime entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, plus typed interface getters.

### Dependencies
- Direct include: `<stdint.h>`.
- Logical dependency on OpenVR runtime/driver processes and interface-version matching at runtime.
- Uses compiler/platform preprocessor branches for ABI attributes and packing.

### Integration role
- Serves as the boundary header between client code (here under Proton VR client tree) and the OpenVR runtime.
- Enables both static type usage (C++ interfaces) and dynamic interface lookup (`VR_GetGenericInterface`) for versioned components.
- Central for compatibility shims: all structs/enums/calling conventions must match runtime exactly.

### Risks
- ABI fragility:
  - Packed structs with `bool`, unions, and platform-dependent calling conventions can break interop if compiler flags or packing differ.
- Version skew:
  - Hardcoded interface strings (`*_Version`) must match runtime-provided versions or lookups fail.
- Preprocessor portability:
  - Nonstandard check `defined(GNUC)` (instead of `__GNUC__`) may rely on external defines; could cause build-path issues on some toolchains.
- Incomplete/deprecated surface:
  - `IVRControlPanel` class body is compiled out (`#if 0`), but forward declaration and `VRControlPanel()` export remain, implying legacy/stub behavior.
- Generated file notice:
  - Manual edits are unsafe and likely to be overwritten.

### Study notes
- Treat this file as ABI/spec, not implementation.
- When tracing behavior, follow interface usage sites and runtime loader logic (`VR_Init` + `VR_GetGenericInterface`).
- Validate assumptions with interface version constants first during debugging.
- For bindings/FFI, prioritize exact struct layout, alignment, and enum value parity.

