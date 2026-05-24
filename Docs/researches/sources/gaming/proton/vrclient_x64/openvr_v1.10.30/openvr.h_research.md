# Research: sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h/chunk-d7242ef85ab7-00001-of-00002_research.md` |
| 2 | 262144-263819 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h/chunk-d7242ef85ab7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d7242ef85ab7-00001-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h` (chunk 1/2, bytes 0-262144)

### Purpose
- Monolithic, generated OpenVR SDK header defining core ABI for SteamVR runtime/client interaction.
- Combines base math/types, enums, error codes, settings keys, and many interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).
- Exposes both low-level C exports (`VR_INTERFACE` functions) and C++ convenience wrappers (`COpenVRContext`).

### Important Symbols / Configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1.10.30`.
- ABI/packing controls:
  - Global `#pragma pack(push, 8)` with Linux/macOS compatibility re-pack blocks (`pack(4)`) for legacy struct layout.
  - Platform linkage/calling macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core type families:
  - Math/pose: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`.
  - Texture submission: `Texture_t`, `VRTextureWithPose_t`, `VRVulkanTextureData_t`, `D3D12TextureData_t`.
  - Events: `EVREventType`, `VREvent_t`, `VREvent_Data_t` union.
- Large enum/config surfaces:
  - Device properties (`ETrackedDeviceProperty`) and errors (`ETrackedPropertyError`).
  - Init/compositor/input/overlay/camera/screenshot errors.
  - Extensive settings key constants (`k_pch_SteamVR_*`, `k_pch_*_Section`, etc.).
- Interface version pins (critical for `VR_GetGenericInterface`), e.g.:
  - `IVRSystem_021`, `IVRCompositor_026`, `IVROverlay_024`, `IVRInput_010`.

### Dependencies
- Minimal hard includes: `<stdint.h>`, later `<string>`.
- Forward declarations to avoid heavy graphics headers:
  - Vulkan: `VkDevice_T`, `VkPhysicalDevice_T`, `VkInstance_T`, `VkQueue_T`.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime dependency on SteamVR/OpenVR loader via exported C API (`VR_Init`, `VR_GetGenericInterface`, etc.).

### Integration Role
- Acts as the single contract boundary between apps/drivers/tools and SteamVR runtime.
- Enables:
  - Runtime startup/shutdown and interface acquisition.
  - Rendering handoff and frame timing through compositor.
  - Device/pose/property polling.
  - Input action system and skeletal data.
  - Overlay/dashboard/notifications/chaperone/camera/screenshot subsystems.
- `COpenVRContext` caches interface pointers and invalidates via init token (`VR_GetInitToken`) for lifecycle safety.

### Risks / Gotchas
- ABI fragility:
  - Struct packing must match platform expectations exactly; comments warn about legacy Linux/macOS mis-pack compatibility.
- Version coupling:
  - Hardcoded interface version strings must match runtime; mismatches fail at `VR_GetGenericInterface`.
- Deprecated paths mixed with modern APIs:
  - Legacy controller APIs coexist with `IVRInput`; easy to use outdated methods accidentally.
- Manual sync points:
  - Compositor submit/timing modes and graphics-API-specific requirements can introduce subtle frame pacing bugs.
- Generated file:
  - “Do not modify directly”; local edits are non-source-of-truth.
- Chunk truncation:
  - Ends mid-function (`COpenVRContext::Clear()`), so full tail definitions and any later interfaces/macros are not visible in this chunk.

### Study Notes
- First-pass mental model:
  1. Startup + interface retrieval (`VR_Init`, `VR_GetGenericInterface`).
  2. Render loop contract (`WaitGetPoses` → render → `Submit`).
  3. Event/property model (`PollNextEvent`, tracked device properties).
  4. Input migration path (`IVRInput` vs legacy controller APIs).
- For implementation work, treat interface version constants and packed structs as “do-not-alter ABI anchors.”
- Cross-check the second chunk before drawing conclusions about final inline helpers, shutdown wiring, and any remaining interfaces.

### Chunk 2: `chunk-d7242ef85ab7-00002-of-00002`

## Chunk `chunk-d7242ef85ab7-00002-of-00002` (`openvr.h`, partial tail)

### Purpose
This chunk defines the public inline initialization/shutdown path for OpenVR client use, plus context cleanup of cached interface pointers.

### Important symbols / configuration
- `COpenVRContext::Clear()` (shown partially): sets many subsystem interface pointers to `nullptr` (`m_pVRSystem`, `m_pVRCompositor`, `m_pVRInput`, etc.), resetting cached state.
- `VR_InitInternal2(EVRInitError*, EVRApplicationType, const char*)`: internal entry point that performs real startup and returns a token.
- `VR_ShutdownInternal()`: internal shutdown entry point.
- `VR_Init(...)` inline wrapper:
  - Calls `VR_InitInternal2`
  - Stores token via `VRToken() = ...`
  - Clears module context (`OpenVRInternal_ModuleContext().Clear()`)
  - Validates `IVRSystem_Version` via `VR_IsInterfaceVersionValid`
  - Retrieves `IVRSystem*` via `VRSystem()` on success
  - On version failure, calls shutdown and returns `VRInitError_Init_InterfaceNotFound`
- `VR_Shutdown()` inline wrapper: delegates to `VR_ShutdownInternal()`.

### Dependencies
- OpenVR types/enums/interfaces: `IVRSystem`, `EVRInitError`, `EVRApplicationType`.
- Internal module globals/helpers: `VRToken()`, `OpenVRInternal_ModuleContext()`, `VRSystem()`, `VR_IsInterfaceVersionValid(...)`.
- Compile guard context: this appears under `OPENVR_INTERFACE_INTERNAL`-related region and closes namespace/file tail.

### Integration role
This is the bridge between app-facing init/shutdown calls and internal loader/runtime state. It enforces interface-version compatibility and centralizes pointer invalidation semantics.

### Risks / gotchas
- All interface pointers become invalid after `VR_Shutdown()` (explicitly documented).
- If caller ignores `peError`, init failures can be silent except for null return.
- Version mismatch triggers immediate shutdown; consumers must handle `nullptr` + error robustly.
- Context clear timing is important: stale cached pointers are avoided, but any external cached raw pointers remain unsafe.

### Study notes
- Trace definitions of `VRToken`, `VRSystem()`, and `OpenVRInternal_ModuleContext()` to understand lifetime/thread-safety.
- Review where `IVRSystem_Version` is defined and how `VR_IsInterfaceVersionValid` resolves versioning.
- Since this is the file tail, earlier declarations in `openvr.h` are required for full subsystem semantics.
