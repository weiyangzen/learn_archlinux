# Research: sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h/chunk-51489ea11c46-00001-of-00002_research.md` |
| 2 | 262144-263874 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h/chunk-51489ea11c46-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-51489ea11c46-00001-of-00002`

## Chunk Notes: `sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h` (bytes 0–262144, partial)

### Purpose
- Monolithic, generated OpenVR C++ API header (SteamVR **1.14.15**) defining:
  - Core VR math/types and handles
  - Error/event/property enums
  - Cross-API texture submission structs (DX/OpenGL/Vulkan/Metal)
  - Main runtime interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.)
  - Interface version strings and global loader/context helpers (`VR_GetGenericInterface`, `COpenVRContext`)

### Important Symbols / Configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1/14/15`.
- ABI/export config:
  - `VR_INTERFACE`, `VR_CALLTYPE`
  - Platform branches for `_WIN32`, `__linux__`, `__APPLE__`.
- Packing/ABI-critical directives:
  - Global `#pragma pack(push, 8)` plus Linux/macOS compatibility `#pragma pack(push, 4)` for legacy structs (`VREvent_t`, `VRControllerState001_t`, render model structs).
- Interface version pins:
  - e.g. `IVRSystem_Version = "IVRSystem_022"`, `IVRCompositor_026`, `IVROverlay_024`, `IVRInput_010`, etc.
- Runtime/loader API:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, `VR_GetInitToken`.
  - `COpenVRContext` caches interface pointers and invalidates them via init token changes.
- High-volume schema enums:
  - `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, many subsystem-specific error enums.

### Dependencies
- Minimal hard includes: `<stdint.h>`, later `<string>`.
- Forward declarations avoid direct heavy dependencies:
  - Vulkan (`VkDevice_T`, `VkInstance_T`, etc.)
  - D3D12 (`ID3D12Resource`, `ID3D12CommandQueue`).
- API consumers must link against OpenVR runtime and match interface version strings exactly.

### Integration Role
- This is the central contract surface between Proton/vrclient-side code and SteamVR/OpenVR runtime.
- All higher-level VR subsystems in this tree likely compile against these exact types, constants, and vtable layouts.
- Interface version strings and struct packing control binary compatibility across process/module boundaries.

### Risks / Pitfalls
- **ABI fragility**: changing packing, enum values, field order, or union members breaks interop.
- **Version skew**: runtime/interface mismatch (`VR_GetGenericInterface`) can fail silently if not checked.
- **Deprecated paths still present**: legacy controller APIs coexist with `IVRInput`; mixing may cause inconsistent behavior.
- **Platform texture semantics differ** (`ETextureType`, Vulkan explicit timing, Metal/IOSurface notes).
- **Event/property breadth**: large enums increase chance of unhandled cases in client code.
- **Chunk is truncated**: ends mid-line in `COpenVRContext` (`VRDebu...`), so final tail content is not visible in this chunk.

### Study Notes
- For understanding call flow, prioritize:
  1. `IVRSystem` (device poses/properties/events)
  2. `IVRCompositor` (frame timing + submit lifecycle)
  3. `IVRInput` (modern action/skeletal input)
  4. `IVROverlay` (UI/event pipeline)
- Keep a compatibility checklist during research:
  - struct packing
  - interface version strings
  - handle lifetime rules (`VR_Shutdown` invalidates pointers)
  - per-graphics-API submission requirements.

### Chunk 2: `chunk-51489ea11c46-00002-of-00002`

## CHUNK Notes — `sources/gaming/proton/vrclient_x64/openvr_v1.14.15/openvr.h` (bytes 262144–263874)

### Purpose
This chunk contains the OpenVR client-side init/shutdown glue:
- Clears cached interface pointers in `COpenVRContext`.
- Declares low-level runtime entry points (`VR_InitInternal2`, `VR_ShutdownInternal`).
- Defines high-level inline wrappers (`VR_Init`, `VR_Shutdown`) used by consumers.

### Important symbols / configuration
- `COpenVRContext::Clear()`
  - Resets all cached subsystem interfaces to `nullptr` (`m_pVRSystem`, `m_pVRCompositor`, `m_pVRInput`, etc.).
- `VR_InitInternal2(EVRInitError*, EVRApplicationType, const char*)`
  - Internal initialization entry with application type and optional startup info.
- `VR_ShutdownInternal()`
  - Internal teardown entry.
- `VR_Init(...)`
  - Calls `VR_InitInternal2`, clears module context cache, validates `IVRSystem_Version` via `VR_IsInterfaceVersionValid`, then fetches `VRSystem()`.
  - On version mismatch: forces shutdown and returns `VRInitError_Init_InterfaceNotFound`.
- `VR_Shutdown()`
  - Thin wrapper to internal shutdown.
- API/ABI macros in use: `VR_INTERFACE`, `VR_CALLTYPE`.
- Guard context: this is inside `#ifdef OPENVR_INTERFACE_INTERNAL` region end.

### Dependencies
- OpenVR core types: `IVRSystem`, `EVRInitError`, `EVRApplicationType`.
- Version symbol/function: `IVRSystem_Version`, `VR_IsInterfaceVersionValid`.
- Global/context helpers: `VRToken()`, `OpenVRInternal_ModuleContext()`, `VRSystem()`.

### Integration role
This is the canonical lifecycle boundary between app code and `vrclient`:
- `VR_Init` establishes runtime linkage and interface compatibility checks.
- `COpenVRContext` cache reset ensures fresh interface resolution after init.
- `VR_Shutdown` marks the point after which all interface pointers are invalid.

### Risks / gotchas
- Pointer lifetime hazard: interfaces become invalid after shutdown; stale pointers are unsafe.
- Error observability: if `peError == nullptr`, caller may miss init failure details.
- Compatibility sensitivity: strict version check can fail with interface mismatches.
- Potential thread-safety concern: global token/context mutation (`VRToken`, context clear) implies careful synchronization by callers.

### Study notes
- Track where `VRToken()`, `VRSystem()`, and `OpenVRInternal_ModuleContext()` are defined to understand handle ownership and lazy interface fetch.
- Verify whether `Clear()` is also called on shutdown paths elsewhere (not shown in this chunk).
- Compare with other OpenVR header versions to see if init semantics or interface list changed.
