# Research: sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h/chunk-09235bd4fe76-00001-of-00002_research.md` |
| 2 | 262144-278193 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h/chunk-09235bd4fe76-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-09235bd4fe76-00001-of-00002`

### `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h` (chunk `00001/00002`)

**Purpose**
- Generated OpenVR SDK header for SteamVR `2.2.3`; defines the ABI contract (types, enums, structs, interfaces, version strings) between VR apps/drivers and the runtime.
- This chunk is the foundational half: core math/types, device properties/events, compositor/input/overlay APIs, settings keys, and many subsystem interfaces.

**Important symbols and configuration**
- Versioning:
  - `k_nSteamVRVersionMajor/Minor/Build = 2.2.3`.
  - Interface version gates like `IVRSystem_Version = "IVRSystem_022"`, `IVRCompositor_028`, `IVROverlay_027`, etc.
- Coordinate/model conventions:
  - Right-handed space; `+Y` up, `+X` right, `-Z` forward; meters.
  - Core math structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors, quaternions.
- Texture submission contract:
  - `Texture_t`, `ETextureType`, `EColorSpace`, `EVRSubmitFlags`, plus Vulkan/D3D12 texture payload structs.
- Property system:
  - `ETrackedDeviceProperty` numeric registry, `PropertyTypeTag_t`, `ETrackedPropertyError`.
- Event system:
  - `EVREventType`, `VREvent_t`, large `VREvent_Data_t` union, many event payload structs.
- ABI/packing controls:
  - `#pragma pack(push, 8)` generally, with Linux/macOS compatibility exceptions using `pack(4)` for specific legacy structs.
- Runtime settings schema:
  - Large set of key constants in sections (`steamvr`, `openxr`, `driver_*`, `camera`, `audio`, etc.) via `IVRSettings`.
- Major interfaces introduced in this chunk:
  - `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`, `IVRCompositor`, `IVRHeadsetView`, `IVRNotifications`, `IVROverlay`, `IVROverlayView`, `IVRRenderModels`, `IVRExtendedDisplay`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, `IVRInput`, `IVRIOBuffer`, partial `IVRSpatialAnchors`.

**Dependencies**
- Direct includes: `<stdint.h>`, later `<string>`.
- Forward-declared external GPU APIs to avoid hard includes:
  - Vulkan handles (`VkInstance_T`, `VkDevice_T`, etc.).
  - D3D12 interfaces (`ID3D12Resource`, `ID3D12CommandQueue`).
- Platform-specific import/export and calling conventions:
  - `VR_INTERFACE`, `VR_CALLTYPE`, `__declspec`/GCC visibility attributes.

**Integration role**
- Serves as the compile-time interoperability layer for Proton’s `vrclient_x64` compatibility path with SteamVR/OpenVR runtime.
- Numeric enums, struct layouts, and interface version strings are the critical compatibility surface for IPC/shared-memory/runtime calls.
- Comments indicate coupled generators (`openvr_interop.cs.py`, `openvr_api_flat.h.py`), implying downstream bindings rely on exact layout stability.

**Risks**
- ABI break risk from packing/alignment mismatches, especially Linux/macOS legacy `pack(4)` structs (`VREvent_t`, controller state, render model structs).
- Interface-version mismatch risk if runtime expects different `IVR*_*` version strings.
- High misuse risk from deprecated APIs still present (legacy controller APIs vs `IVRInput`).
- Texture submission errors from wrong `ETextureType`/flags/device pairing are explicitly called out by compositor error enums.
- Property/event numeric IDs are extensive and sparse; accidental remapping or assumptions can break compatibility.

**Study notes**
- Read this file as a protocol spec, not implementation.
- For behavior tracing, prioritize:
  - Frame loop path: `IVRCompositor::WaitGetPoses` → `Submit`.
  - Device metadata path: `IVRSystem` + `ETrackedDeviceProperty`.
  - Input migration path: legacy controller APIs vs `IVRInput`.
- This is a partial chunk ending mid-`IVRSpatialAnchors`; remaining declarations are in chunk `00002/00002`.

### Chunk 2: `chunk-09235bd4fe76-00002-of-00002`

### `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h` (chunk `00002/00002`)

**Purpose**
- This tail section defines late-stage public API glue for OpenVR:
  - `IVRDebug` interface (profiling + driver debug request channel).
  - Global init/runtime query APIs (`VR_Init`, `VR_Shutdown`, runtime presence/path/error helpers).
  - `COpenVRContext`, a lazy interface cache and global accessor hub (`VRSystem()`, `VRCompositor()`, etc.).

**Important symbols/config**
- `EVRDebugError`, `VrProfilerEventHandle_t`, `IVRDebug`, `IVRDebug_Version = "IVRDebug_001"`.
- Runtime entrypoints:
  - `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetRuntimePath`.
  - `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Compatibility typedefs for old SDK naming (`HmdError`, `TrackedDeviceClass`, etc.).
- `VRToken()` static token + `COpenVRContext::CheckClear()` to invalidate cached interfaces when init token changes.
- Internal hooks used by wrapper init/shutdown:
  - `VR_InitInternal2(...)`
  - `VR_ShutdownInternal()`.

**Dependencies**
- Relies on many interface types/version constants declared elsewhere in `openvr.h` (e.g., `IVRSystem`, `IVRInput`, `IVRSpatialAnchors`, etc.).
- Depends on runtime-loaded `vrclient` implementation behind `VR_GetGenericInterface` and `VR_InitInternal2`.

**Integration role**
- This is the ergonomic app-facing layer: app calls `VR_Init`, then uses global accessors (`VRCompositor()`, `VRInput()`, etc.) instead of manually querying each interface.
- `COpenVRContext` centralizes pointer caching and reduces repeated interface lookup overhead.

**Risks / edge cases**
- Interface pointers become invalid after `VR_Shutdown`; misuse can cause stale-pointer bugs.
- Most accessor methods ignore `EVRInitError` from `VR_GetGenericInterface`; failures surface as null pointers only.
- Inconsistency: `VRIOBuffer()` in this snippet does not call `CheckClear()` before cache use, unlike most other accessors; possible stale cache behavior across re-init cycles.
- `OpenVRInternal_ModuleContext()` uses a raw static buffer and cast to bypass constructor; low-level pattern may have readability/maintenance risk and unclear thread-safety guarantees.

**Study notes**
- Init flow worth memorizing:
  1. `VR_InitInternal2` sets token.
  2. Context cache `Clear()`.
  3. Validate `IVRSystem_Version`.
  4. Return `VRSystem()` or fail with `VRInitError_Init_InterfaceNotFound`.
- `DriverDebugRequest` response is capped (doc says up to 32k, truncates to caller buffer, returns required/actual size including null).
- This chunk starts mid-comment from `IVRSpatialAnchors`; full anchor descriptor semantics are partially outside this view.
