# Research: sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h/chunk-ad7de3763886-00001-of-00002_research.md` |
| 2 | 262144-276145 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h/chunk-ad7de3763886-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ad7de3763886-00001-of-00002`

## `openvr.h` (chunk `ad7de3763886-00001-of-00002`, bytes `0-262144`)

**Purpose**
- Generated C++ API surface for OpenVR/SteamVR (`k_nSteamVRVersion* = 2.0.10`), defining ABI-stable types, enums, structs, constants, and interface vtables.
- Serves as the contract between VR runtime, apps, drivers, compositor, overlays, input, camera, and tooling.

**Important symbols and configuration**
- Core math/pose types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`, `VRBoneTransform_t`.
- Texture/compositor path: `Texture_t`, `VRTextureBounds_t`, `VRTextureWithPose*`, `VRVulkanTextureData_t`, `D3D12TextureData_t`, `EVRSubmitFlags`.
- Large protocol enums:
  - Device/property/state/event: `ETrackedDeviceProperty`, `ETrackedPropertyError`, `EVREventType`, `EVRState`, `ETrackingUniverseOrigin`.
  - Error domains: `EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, `EVRTrackedCameraError`, etc.
- Interface version pins (runtime dispatch keys), e.g.:
  - `IVRSystem_Version = "IVRSystem_022"`
  - `IVRCompositor_Version = "IVRCompositor_027"`
  - `IVROverlay_Version = "IVROverlay_027"`
  - `IVRInput_Version = "IVRInput_010"`
- ABI/platform controls:
  - `#pragma pack(push, 8)` with Linux/macOS compatibility repacking to 4 for legacy structs.
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Annotation macros for codegen/static tooling: `VR_OUT_*`, `VR_ARRAY_COUNT`, etc.

**Dependencies**
- Direct include: `<stdint.h>`, `<string>` (later section).
- Forward-declared external APIs to avoid hard includes:
  - Vulkan: `VkInstance_T`, `VkDevice_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Implicit dependency on SteamVR runtime implementing matching interface versions.

**Integration role**
- This header is the canonical API definition likely mirrored by Proton/vrclient shims.
- Numeric enum/property/event IDs and struct layouts are integration-critical for IPC/shared-memory/event decoding.
- Comments explicitly note interop coupling (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) when certain unions/structs change.

**Risks**
- ABI fragility: packing, bool/struct layout, and platform-specific alignment must match exactly.
- Version mismatch risk: interface string/version drift causes runtime binding failures.
- Deprecated-but-present APIs (legacy controller paths, mirror-window paths, etc.) can mislead new integrations.
- Huge enum spaces increase risk of silent wrong-ID handling if code hardcodes stale values.
- This chunk ends mid-`IVRDebug` comment/function docs; analysis is partial by file.

**Study notes**
- Read in layers: `public_vrtypes`/`vrtypes` (data ABI) → subsystem interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).
- Treat all `*_Version` constants as hard compatibility gates.
- Pay special attention to:
  - event payload union `VREvent_Data_t` vs `EVREventType`,
  - texture type/submit flag combinations,
  - tracking-origin semantics (`Seated`, `Standing`, `RawAndUncalibrated`),
  - Linux/macOS mis-pack compatibility blocks.

### Chunk 2: `chunk-ad7de3763886-00002-of-00002`

## CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h` (bytes 262144-276145)

### Purpose (in this chunk)
Defines the public OpenVR runtime entrypoints and the inline module-context helper layer used after init:
- lifecycle/API discovery (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`, etc.)
- lazy interface accessors via `COpenVRContext`
- compatibility typedef aliases for older SDK naming
- final `VR_Init` wrapper behavior around `VR_InitInternal2`

### Important symbols/config
- `IVRDebug_Version = "IVRDebug_001"`: interface version string for debug interface lookup.
- `VR_Init(...)` / `VR_Shutdown()`: main inline lifecycle wrappers.
- `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetRuntimePath`: runtime presence/probing.
- `VR_GetGenericInterface(const char*, EVRInitError*)`: central dynamic interface resolver.
- `VR_GetInitToken()`: token used to detect runtime reinit/reload.
- `VRToken()` static: module-level cached token.
- `COpenVRContext`:
  - stores cached pointers for many interfaces (`IVRSystem`, `IVRCompositor`, `IVRInput`, etc.)
  - `CheckClear()` resets cache when init token changes.
  - per-interface getters lazily call `VR_GetGenericInterface`.
  - `Clear()` nulls all cached pointers.
- `OpenVRInternal_ModuleContext()`: returns a static storage-backed `COpenVRContext` instance via cast.
- `VR_InitInternal2` / `VR_ShutdownInternal`: lower-level exported lifecycle calls used by wrappers.
- Preprocessor guard: this block is excluded when `OPENVR_INTERFACE_INTERNAL` is defined.

### Dependencies and coupling
- Depends on previously declared interface types and version constants (`IVRSystem_Version`, `IVRInput_Version`, etc.).
- Relies on runtime-provided generic interface factory semantics.
- Coupled to token-based invalidation (`VR_GetInitToken`) to avoid stale interface pointers across reinit.

### Integration role
This is the convenience layer most consumers use:
1. call `VR_Init`
2. get typed interfaces through `VRSystem()`, `VRCompositor()`, `VRInput()`, etc.
3. call `VR_Shutdown` when done

It centralizes lazy loading and cache invalidation logic so callers do not repeatedly resolve interfaces manually.

### Risks / pitfalls
- Interface pointers become invalid after shutdown; misuse can lead to UAF-style bugs.
- Getter methods generally ignore `EVRInitError` from `VR_GetGenericInterface`; failures surface as null pointers with little local diagnostics.
- `OpenVRInternal_ModuleContext()` uses raw static storage + cast (“bypass zero-init constructor” comment): safe only if layout/initialization assumptions hold.
- Thread-safety is not explicit; concurrent init/shutdown/getter access may race in consumers.
- `VRIOBuffer()` in this chunk lacks `CheckClear()` (unlike most getters), so behavior differs and may retain stale pointer if token changes.

### Study notes
- Treat `VR_GetInitToken` + `CheckClear` as the key resilience mechanism.
- Track interface version-string constants carefully; mismatch triggers `VRInitError_Init_InterfaceNotFound`.
- For robust integrations, add null checks and external error logging around interface acquisition, since inline getters are lightweight and mostly silent.
