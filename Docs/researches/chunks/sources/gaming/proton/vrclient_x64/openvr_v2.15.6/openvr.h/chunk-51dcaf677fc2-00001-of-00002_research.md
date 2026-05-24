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
