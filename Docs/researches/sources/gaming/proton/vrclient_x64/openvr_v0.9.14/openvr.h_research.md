# Research: sources/gaming/proton/vrclient_x64/openvr_v0.9.14/openvr.h

Source group: `group-018237-9cc1405c1420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v0.9.14/openvr.h`

### Purpose
Single generated C++ API header for OpenVR SDK `0.9.14`, bundling core types, enums, and interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.) plus global entrypoints (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, typed accessors).

### Important symbols / configuration
- ABI + platform macros:
  - `#pragma pack(push, 4)` on Linux/macOS, `pack(8)` elsewhere.
  - `VR_INTERFACE` (`dllimport/dllexport` or GCC visibility) and `VR_CALLTYPE` (`__cdecl` on Windows).
- Foundational types:
  - Math/pose: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors.
  - Device/event/state: `TrackedDevicePose_t`, `VREvent_t`, `VREvent_Data_t`, `VRControllerState_t`.
  - Texture/compositor: `Texture_t`, `VRTextureBounds_t`, `HiddenAreaMesh_t`, `Compositor_FrameTiming`.
- Interface version pins (critical for `VR_GetGenericInterface`):
  - `IVRSystem_Version = "IVRSystem_010"`
  - `IVRCompositor_Version = "IVRCompositor_010"`
  - `IVROverlay_Version = "IVROverlay_008"`
  - plus Applications/Settings/Chaperone/RenderModels/TrackedCamera/ExtendedDisplay versions.
- Runtime settings keys exported as constants (e.g. `k_pch_SteamVR_*`, `k_pch_Lighthouse_*`, `k_pch_Null_*`, `k_pch_Perf_*`).

### Dependencies
- Direct: `<stdint.h>`.
- Implicit/runtime: OpenVR runtime/`vrclient` shared library; SteamVR driver stack for most functionality.
- Compiler-specific annotations via `VR_CLANG_ATTR` family; no-op on non-clang.

### Integration role
Defines the contract between client code (game/runtime bridge) and OpenVR runtime:
- App lifecycle via `VR_Init`/`VR_Shutdown`.
- Interface acquisition by version string.
- Rendering/tracking loop through `IVRSystem` + `IVRCompositor`.
- Optional subsystems: overlays, chaperone, settings, render models, tracked camera, app management.

### Risks
- High ABI fragility: struct packing/calling convention mismatches can corrupt data across module boundaries.
- Version skew: wrong `IVR*_*` string causes interface lookup failures.
- Deprecated/legacy surface: old SDK (0.9.x) may miss newer runtime behavior/features.
- Ownership hazards:
  - `IVRRenderModels` requires explicit `FreeRenderModel`/`FreeTexture`.
  - `IVRTrackedCamera` frames must be released (`ReleaseVideoStreamFrame`) to avoid buffer degradation.
- API mode constraints:
  - `IVRExtendedDisplay` incompatible with compositor/direct mode.
  - Input/scene focus and overlay permissions can cause non-obvious runtime errors.

### Study notes
- First read path: `VR_Init` → `VRSystem()`/`VRCompositor()` → frame loop (`WaitGetPoses`, `Submit`) → shutdown.
- Track enums by subsystem (`EVRInitError`, `EVRCompositorError`, `EVROverlayError`) for diagnostics mapping.
- Treat this header as generated/authoritative ABI spec, not implementation logic.

