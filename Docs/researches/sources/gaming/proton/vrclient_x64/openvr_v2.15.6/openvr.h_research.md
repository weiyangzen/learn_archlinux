# Research: sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h/chunk-51dcaf677fc2-00001-of-00002_research.md` |
| 2 | 262144-296204 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h/chunk-51dcaf677fc2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-51dcaf677fc2-00001-of-00002`

## `openvr.h` (chunk `00001/00002`): API surface and ABI contract core

### Purpose
- Defines a large, generated C++ ABI for OpenVR/SteamVR (`2.15.6`) used by apps, overlays, and drivers.
- Establishes shared data layouts, enums, constants, event schemas, texture submission contracts, and major runtime interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.).
- Serves as a compatibility boundary: interface version strings (`"IVRSystem_026"`, `"IVRCompositor_029"`, etc.) and struct packing are part of binary compatibility.

### Important symbols and configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 2/15/6`.
- ABI/packing controls:
- `#pragma pack(push, 8)` as baseline.
- Linux/macOS compatibility exceptions with `#pragma pack(push, 4)` for historically mis-packed structs (`VREvent_t`, `VRControllerState001_t`, render model structs).
- Cross-platform export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core math/pose types: `HmdMatrix*`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`.
- Texture submission model:
- `Texture_t`, `ETextureType`, `EColorSpace`, `EVRSubmitFlags`.
- Extended payload wrappers (`VRTextureWithPose_t`, `...WithDepth`, `...WithMotion`).
- Property/event ID spaces:
- Massive enums (`ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`) include reserved/vendor ranges for forward expansion.
- Key interfaces exposed in this chunk:
- `IVRSystem`, `IVRApplications`, `IVRSettings` (+ `CVRSettingHelper`), `IVRChaperone`, `IVRChaperoneSetup`, `IVRCompositor`, `IVRHeadsetView`, `IVRNotifications`, `IVROverlay`, `IVROverlayView`, `IVRRenderModels`, `IVRExtendedDisplay`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, and start of `IVRInput`.
- Runtime settings key namespace constants (e.g., `k_pch_SteamVR_*`, `k_pch_Lighthouse_*`, `k_pch_audio_*`) centralize string keys used via `IVRSettings`.

### Dependencies
- Hard dependency on fixed-width integer types (`stdint.h`).
- Forward declarations avoid direct headers for Vulkan (`Vk*`) and D3D12 (`ID3D12*`), reducing include coupling while preserving pointer ABI.
- Optional STL use gated by `OPENVR_NO_STL` in settings helper wrappers.
- Implicit dependency on SteamVR runtime implementing these exact interface versions and binary layouts.

### Integration role
- Primary integration contract for:
- Scene apps submitting frames and polling poses/events (`IVRSystem`, `IVRCompositor`).
- Overlay/dashboard apps (`IVROverlay`, `IVRNotifications`, `IVRHeadsetView`).
- Device/driver/runtime management and settings (`IVRDriverManager`, `IVRSettings`, tracked device properties).
- Input/action system bridge (`IVRInput`, partially visible here).
- Functions as the shared vocabulary across app-runtime-driver boundaries: handles, enums, and string keys must match exactly.

### Risks and pitfalls
- ABI fragility:
- Changing packing, field order, enum values, or interface version strings breaks binary compatibility.
- Several comments explicitly warn that certain struct changes require syncing generated interop layers.
- Platform-specific packing quirks on Linux/macOS are easy to get wrong in custom bindings.
- Deprecated APIs coexist with current ones (legacy controller APIs vs `IVRInput`), causing migration confusion.
- Many APIs return required-buffer sizes; caller must follow two-pass buffer patterns to avoid truncation/`BufferTooSmall`.
- Large numeric enum spaces include deprecated/reserved holes; assumptions about contiguous ranges are unsafe.
- Generated file warning means local edits are not durable and may diverge from upstream generators.

### Study notes
- Treat this header as an ABI spec, not just declarations.
- For onboarding, trace in this order:
- Pose/render path: `IVRSystem` + `IVRCompositor`.
- Event/property model: `EVREventType`, `VREvent_t`, `ETrackedDeviceProperty`.
- Overlay path: `IVROverlay` + event routing.
- Input modern path: `IVRInput` (continues in chunk 2).
- When building bindings, validate:
- Struct sizes/alignment per platform.
- Interface version strings requested at runtime.
- Handle invalid constants (`k_ulInvalid*`) and error enums exhaustively.

### Chunk 2: `chunk-51dcaf677fc2-00002-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h` (CHUNK `chunk-51dcaf677fc2-00002-of-00002`)

- **Purpose**
  - Defines the late-section OpenVR client API surface: advanced `IVRInput` methods, plus full interfaces for `IVRIOBuffer`, `IVRSpatialAnchors`, `IVRDebug`, and `IVRIPCResourceManagerClient`.
  - Provides global init/shutdown entry points (`VR_Init`, `VR_Shutdown`) and the lazy interface-access context (`COpenVRContext`) used by helper functions like `VRSystem()`, `VRInput()`, etc.

- **Important symbols/configuration**
  - Interface version constants gate ABI compatibility:
    - `IVRInput_Version = "IVRInput_011"`
    - `IVRIOBuffer_Version = "IVRIOBuffer_002"`
    - `IVRSpatialAnchors_Version = "IVRSpatialAnchors_001"`
    - `IVRDebug_Version = "IVRDebug_001"`
    - `IVRIPCResourceManagerClient_Version = "IVRIPCResourceManagerClient_003"`
  - `IVRInput` segment covers:
    - pose/eye-tracking reads (`...RelativeToNow`, `...ForNextFrame`)
    - skeletal static/dynamic/compressed data
    - haptics (`TriggerHapticVibrationAction`)
    - binding/origin introspection and UI (`OpenBindingUI`, `ShowBindingsForActionSet`)
  - `COpenVRContext` caches interface pointers and invalidates them via `VR_GetInitToken()` in `CheckClear()`.
  - `VR_Init` flow:
    - calls `VR_InitInternal2`, clears context, validates `IVRSystem` version, calls `SetSDKVersion`, and hard-shuts down on error.

- **Dependencies**
  - Heavy dependency on previously defined OpenVR enums/types (`EVRInputError`, `EVRInitError`, `IVRSystem`, `TrackedDeviceIndex_t`, `SharedTextureHandle_t`, etc.).
  - IPC resource manager API explicitly depends on Vulkan concepts (`VkFormat`, usage/create flags) and Linux DMA-BUF paths (`GetDmabufFormats`, `ImportDmabuf`, `ReceiveSharedFd`).

- **Integration role**
  - This chunk is the runtime-facing bridge for client apps (or Proton translation layers) to acquire interfaces dynamically and perform input, tracking, anchors, debugging, and shared GPU resource operations.
  - The inline global accessors (`VRCompositor()`, `VRDebug()`, etc.) standardize access through one module-local context.

- **Risks**
  - ABI/version mismatch risk if requested interface version strings diverge from runtime.
  - Lifetime hazards: pointers become invalid after `VR_Shutdown`; stale pointers possible if caller bypasses context helpers.
  - Linux-specific DMA-BUF paths are conditional in practice; portability assumptions can break.
  - `OpenVRInternal_ModuleContext()` uses a raw static buffer and cast to bypass constructor semantics, which is low-level and fragile if layout assumptions change.

- **Study notes**
  - Trace call chain: `VR_Init` -> `VR_InitInternal2` -> `VR_GetGenericInterface` -> cached interface methods.
  - Cross-check how often `CheckClear()` is called; `VRIOBuffer()` notably omits `CheckClear()` here, worth validating against full header/runtime behavior.
  - For input behavior, map `UpdateActionState` timing (from earlier chunk) to pose/eye/skeletal read methods in this chunk.
