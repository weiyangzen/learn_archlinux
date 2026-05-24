# Research: sources/gaming/proton/vrclient_x64/openvr_v1.16.8/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v1.16.8/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.16.8/openvr.h/chunk-f7a901347e0e-00001-of-00002_research.md` |
| 2 | 262144-266796 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.16.8/openvr.h/chunk-f7a901347e0e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f7a901347e0e-00001-of-00002`

## `openvr.h` (chunk `f7a901347e0e-00001-of-00002`) — partial source analysis

### Purpose
Defines the OpenVR C++ API surface for SteamVR 1.16.8: core math/pose types, error/status enums, event payloads, texture interop structs, and major interface classes (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).  
This chunk is the contract layer (ABI + method signatures), not implementation.

### Important symbols and configuration
- **Versioning**
  - `k_nSteamVRVersionMajor/Minor/Build = 1.16.8`
  - Per-interface version strings (e.g., `IVRSystem_022`, `IVRCompositor_027`, `IVRInput_010`) are critical for `VR_GetGenericInterface`.
- **ABI / packing controls**
  - Global `#pragma pack(push, 8)` for many structs.
  - Linux/macOS compatibility exceptions with `#pragma pack(push, 4)` for legacy mis-packed structs (`VREvent_t`, controller/render-model structs).
- **Platform export/call macros**
  - `VR_INTERFACE`, `VR_CALLTYPE`, `_WIN32`/GCC visibility logic determine linkage/calling convention.
- **Runtime/bootstrap API**
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, token-based cache invalidation via `VR_GetInitToken`.
- **High-volume enum namespaces**
  - Device/property/event/error taxonomies: `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, compositor/input/overlay/camera/render-model errors, etc.
- **Settings key registry**
  - Large set of `k_pch_*` constants (SteamVR, drivers, camera, audio, power, dashboard, input). These are effectively stable config schema keys.
- **Context helper**
  - `COpenVRContext` lazily caches interface pointers and refreshes on init-token changes (chunk ends mid-definition).

### Dependencies
- Minimal hard includes: `<stdint.h>`, later `<string>`.
- Graphics APIs are forward-declared only:
  - Vulkan: `VkDevice_T`, `VkInstance_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- API boundary is mostly opaque handles + POD structs, reducing compile-time coupling to graphics headers.

### Integration role
- Primary integration point for:
  - **Applications** (scene, overlay, utility, OpenXR bridge types),
  - **Drivers/runtime** interaction via properties/events,
  - **Rendering pipelines** (DX/OpenGL/Vulkan texture submission),
  - **Input/action system** (manifest + action handles + skeletal/haptics),
  - **Compositor/overlay/chaperone/camera subsystems**.
- Serves as the single authoritative ABI contract between client binaries and SteamVR runtime.

### Risks and sharp edges
- **ABI fragility**: packing, struct size, field order, and calling conventions must match exactly across platforms.
- **Version mismatch risk**: interface version strings are strict; wrong version causes runtime failures.
- **Legacy/deprecated paths**: many methods/enums are deprecated but still present; mixing legacy controller APIs with action-based input can cause confusion.
- **Event/enum breadth**: very large enums increase maintenance risk and error-handling gaps if switch statements are incomplete.
- **Interop notes embedded in comments**: some structs require manual sync with generator scripts (`openvr_interop.cs.py`, `openvr_api_flat.h.py`).

### Study notes
- Read this header as an **ABI spec**, not idiomatic modern C++ API.
- For practical use, focus first on:
  1. `IVRSystem` + pose/property/event loops,
  2. `IVRCompositor::WaitGetPoses/Submit`,
  3. `IVRInput` action flow (`SetActionManifestPath` → handles → `UpdateActionState`),
  4. overlay lifecycle (`IVROverlay`).
- Treat all `*_Version` strings and struct packing directives as mandatory compatibility anchors.
- Chunk is incomplete (ends in `COpenVRContext` member list), so final helper class details and possible trailing APIs are in chunk 2.

### Chunk 2: `chunk-f7a901347e0e-00002-of-00002`

### `sources/gaming/proton/vrclient_x64/openvr_v1.16.8/openvr.h` (chunk `f7a901347e0e-00002-of-00002`)

**Purpose**
- Defines the module-level OpenVR context access pattern and lifecycle wrappers for init/shutdown.
- Exposes global-style inline getters (`VRSystem()`, `VRCompositor()`, etc.) that route through a shared `COpenVRContext`.

**Important symbols / configuration**
- `COpenVRContext` member pointers: caches interface pointers (`IVRSystem`, `IVRCompositor`, `IVRInput`, `IVRSpatialAnchors`, `IVRDebug`, etc.).
- `OpenVRInternal_ModuleContext()`: returns a static storage-backed context via cast (`void* ctx[...]`), explicitly “bypass zero-init constructor”.
- Inline interface accessors: `VRSystem()`, `VRChaperone()`, `VROverlay()`, `VRInput()`, etc.
- `COpenVRContext::Clear()`: nulls all cached interface pointers.
- Lifecycle APIs:
- `VR_InitInternal2(...)` / `VR_ShutdownInternal()` declared as core internal entry points.
- `VR_Init(...)` wrapper: sets token (`VRToken()`), clears context, validates `IVRSystem_Version`, returns `IVRSystem*` or sets `EVRInitError`.
- `VR_Shutdown()`: thin wrapper over internal shutdown.

**Dependencies**
- OpenVR interface types and version constants: `IVRSystem_Version`, `EVRInitError`, `EVRApplicationType`, all `IVR*` interfaces.
- Macro/API conventions: `VR_INTERFACE`, `VR_CALLTYPE`.
- External runtime loading/dispatch behavior (comment references finding active `vrclient.dll`).

**Integration role**
- Serves as the central C/C++ header-level bridge between app code and vrclient runtime.
- Standard call flow implied: `VR_Init(...)` → use getters for subsystem interfaces → `VR_Shutdown()`.

**Risks**
- Global mutable singleton-like context with no visible locking; potential thread-safety/race concerns around init/shutdown/getters.
- Pointer lifetime hazard: all previously retrieved interface pointers become invalid after shutdown.
- Static `void*` storage + cast pattern is non-idiomatic and may be sensitive to alignment/strict aliasing assumptions.
- If `peError == nullptr`, caller loses direct error code and must infer failure from returned pointer.

**Study notes**
- This chunk is the tail of the file; construction of `COpenVRContext` getter methods (how pointers are populated) is outside this excerpt.
- The design favors lightweight inline call sites with centralized runtime token/context management.
