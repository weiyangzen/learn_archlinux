# Research: sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h/chunk-1ec98b5ae229-00001-of-00002_research.md` |
| 2 | 262144-271020 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h/chunk-1ec98b5ae229-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1ec98b5ae229-00001-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h` (chunk 1/2)

### Purpose
This is the generated OpenVR C++ API surface for SteamVR 1.26.7 (`k_nSteamVRVersionMajor/Minor/Build`). It defines ABI-stable types, enums, constants, and interface vtables used by apps, overlays, drivers, and compatibility layers.

### Important symbols and configuration
- Core math/data structs: `HmdMatrix*`, `HmdVector*`, `HmdQuaternion*`, `TrackedDevicePose_t`, texture wrapper structs (`Texture_t`, `VRTextureWithPose*`).
- Cross-API texture/graphics interop: `ETextureType`, `EColorSpace`, `VRVulkanTextureData_t`, `D3D12TextureData_t`.
- Large protocol enums:
  - Device/events/properties: `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, `EVRCompositorError`, etc.
  - Input/action/skeleton APIs: `IVRInput` types and handles.
- Interface version pins (critical for `VR_GetGenericInterface`), e.g.:
  - `IVRSystem_Version = "IVRSystem_022"`
  - `IVRCompositor_Version = "IVRCompositor_027"`
  - many others (`IVROverlay`, `IVRRenderModels`, `IVRTrackedCamera`, etc.).
- ABI/annotation macros:
  - Packing directives (`#pragma pack(push,8)` with Linux/macOS compatibility `pack(4)` exceptions).
  - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
  - Annotation helpers (`VR_OUT_STRING`, `VR_ARRAY_COUNT`, etc.) for tooling/bindings.
- Runtime/settings key registry via string constants (`k_pch_SteamVR_*`, `k_pch_Camera_*`, `k_pch_audio_*`, etc.).
- Inline context helper starts near chunk end: `COpenVRContext` caches interface pointers and invalidates by `VR_GetInitToken()`.

### Dependencies
- Direct includes: `<stdint.h>`, later `<string>`.
- Forward declarations avoid heavy headers:
  - Vulkan handles (`VkInstance_T`, `VkDevice_T`, etc.)
  - D3D12 types (`ID3D12Resource`, `ID3D12CommandQueue`).
- Strong dependence on platform macros (`_WIN32`, `__linux__`, `__APPLE__`, GCC visibility attributes).

### Integration role
This header is the contract boundary for `vrclient`/SteamVR interop. In Proton-like environments, it is the authoritative type/interface map for:
- Loading runtime interfaces by version string.
- Submitting frames to compositor and handling events/properties.
- Managing overlays, input actions, chaperone, tracked camera, render models, and screenshots.

### Risks and sharp edges
- ABI fragility: packing/calling convention mistakes will corrupt data across process boundaries.
- Version mismatch risk: wrong `IVR*_*Version` string causes interface fetch failures.
- Deprecated-but-present APIs can mislead (`GetControllerState`, older app types, mirror window methods).
- Manual sync warnings in comments (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) indicate binding generators can drift.
- Handle/resource lifetime is strict (`VR_Shutdown`, release methods for textures/views).
- Massive enums/settings key space is error-prone for hardcoded numeric/string use.

### Study notes
- Treat this as an interface catalog, not business logic.
- First-pass reading strategy:
  1. Map interface version strings and top-level `VR_*` entry points.
  2. Trace lifecycle path: `VR_Init` → `IVRSystem`/`IVRCompositor` → submit/poll.
  3. Cross-check structs marked with special packing/comments.
- This chunk ends mid-`COpenVRContext` (partial file view); remaining inline accessors and helpers are likely in chunk 2.

### Chunk 2: `chunk-1ec98b5ae229-00002-of-00002`

### CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h` (bytes 262144-271020)

**Purpose**
- Implements the inline, module-local OpenVR interface access layer for many subsystems (`IVROverlay`, `IVRInput`, `IVRTrackedCamera`, etc.).
- Provides init/shutdown wrappers (`VR_Init`, `VR_Shutdown`) around internal runtime entry points and interface-version checks.

**Important symbols/configuration**
- `COpenVRContext` getters lazily cache interface pointers via `VR_GetGenericInterface(<Interface>_Version, &eError)`.
- `OpenVRInternal_ModuleContext()` returns a function-static storage block cast to `COpenVRContext` (“bypass zero-init constructor” pattern).
- Global inline accessors (`VRSystem()`, `VRCompositor()`, `VRInput()`, etc.) forward through module context.
- `COpenVRContext::Clear()` nulls all cached interface pointers.
- `VR_InitInternal2`, `VR_ShutdownInternal` are declared as core runtime hooks.
- `VR_Init(...)` flow:
  1. calls `VR_InitInternal2`,
  2. stores token (`VRToken() = ...`),
  3. clears cached context,
  4. validates `IVRSystem_Version`,
  5. returns `VRSystem()` or shuts down with `VRInitError_Init_InterfaceNotFound`.

**Dependencies**
- OpenVR runtime C API functions/types: `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_InitInternal2`, `VR_ShutdownInternal`, `EVRInitError`, `EVRApplicationType`.
- Interface version constants (`IVRSystem_Version`, `IVRInput_Version`, etc.).
- Internal token/check mechanism (`VRToken()`, `CheckClear()`) from elsewhere in this header.

**Integration role**
- This is the “thin binding/cache” layer most callers hit first; it centralizes interface acquisition and lifetime assumptions.
- It decouples callers from direct `VR_GetGenericInterface` calls while keeping ABI-facing code header-inline for consumers like Proton/vrclient integrations.

**Risks / edge cases**
- Getter-local `eError` values are ignored; failures silently become `nullptr` pointers.
- Likely not thread-safe: lazy cache writes/read happen without synchronization.
- `VRIOBuffer()` notably lacks `CheckClear()` (present in most other getters), creating potential stale-pointer risk across re-init cycles.
- `OpenVRInternal_ModuleContext()` uses raw storage + cast; this pattern can be fragile (lifetime/aliasing assumptions).
- `VR_Shutdown()` does not clear cached pointers directly; safety depends on later `CheckClear()` behavior.

**Study notes**
- Track how `CheckClear()` and `VRToken()` are implemented; they are critical to pointer invalidation semantics.
- Confirm whether `VRIOBuffer()` omission is intentional (historical API quirk) or a consistency bug.
- When consuming these accessors, treat returned interfaces as nullable and re-init-sensitive.
