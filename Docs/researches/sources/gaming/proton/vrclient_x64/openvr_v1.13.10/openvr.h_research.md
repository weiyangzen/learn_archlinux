# Research: sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h/chunk-deb2a7c54095-00001-of-00002_research.md` |
| 2 | 262144-263642 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h/chunk-deb2a7c54095-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-deb2a7c54095-00001-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h` (Chunk 1/2)

### Purpose
Generated OpenVR SDK header (SteamVR API, version `1.13.10`) that defines the core ABI contract for VR clients: types, enums, error codes, settings keys, and major interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).

### Important symbols and configuration
- Versioning and ABI:
  - `k_nSteamVRVersionMajor/Minor/Build`
  - interface version strings like `IVRSystem_Version = "IVRSystem_022"`, `IVRCompositor_Version = "IVRCompositor_026"`.
- Platform/ABI macros:
  - `VR_INTERFACE`, `VR_CALLTYPE`
  - `#pragma pack(push, 8)` plus Linux/macOS compatibility `pack(push, 4)` blocks for historically mis-packed structs.
- Core data model:
  - transforms/vectors/quaternions (`HmdMatrix34_t`, `HmdVector3_t`, `HmdQuaternionf_t`)
  - texture payload types (`Texture_t`, `VRVulkanTextureData_t`, `D3D12TextureData_t`)
  - tracking/event payloads (`TrackedDevicePose_t`, `VREvent_t`, `VREvent_Data_t`).
- Large enum surfaces:
  - tracking/device classes, event IDs, property IDs, many error domains (`EVRInitError`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`, etc.).
- Runtime settings keyspace:
  - many `k_pch_*` string constants for sections/keys (`steamvr`, `camera`, `audio`, `power`, `dashboard`, etc.).
- Context helper:
  - `COpenVRContext` lazy-loads interfaces through `VR_GetGenericInterface`, guarded by `VR_GetInitToken()` change detection.

### Dependencies
- Standard headers: `<stdint.h>`, `<string>`.
- Graphics APIs via forward declarations only:
  - Vulkan (`VkInstance_T`, `VkDevice_T`, etc.)
  - D3D12 (`ID3D12Resource`, `ID3D12CommandQueue`).
- Hard dependency on OpenVR runtime exports:
  - `VR_GetGenericInterface`, `VR_IsHmdPresent`, `VR_GetInitToken`, `VR_Init`/`VR_Shutdown` wrappers.

### Integration role
- Serves as the central public header a client compiles against to talk to SteamVR/OpenVR runtime.
- Defines both low-level interop structures and high-level service interfaces (system, compositor, overlays, input, camera, screenshots, resources, driver manager).
- In this repo context (`proton/vrclient_x64`), it is likely the authoritative API surface used for vrclient compatibility and binding generation.

### Risks
- ABI fragility:
  - incorrect struct packing/alignment on non-Windows can break event/state decoding.
- Version-coupling:
  - interface version string mismatches can fail `VR_GetGenericInterface` calls at runtime.
- Enum/property sprawl:
  - many deprecated/reserved values; hardcoded assumptions can regress across runtime versions.
- Lifetime/state hazards:
  - interface pointers are only valid until `VR_Shutdown`; `COpenVRContext` token invalidation must be respected.
- Maintenance note in file:
  - comments indicate manual sync requirements (e.g., `openvr_interop.cs.py`) when changing certain unions/structs.

### Study notes
- Treat this header as ABI spec, not implementation.
- For practical call flow, focus first on:
  - `IVRSystem` (pose/properties/events),
  - `IVRCompositor` (frame loop),
  - `IVRInput` (actions/poses/haptics),
  - `IVROverlay` (UI and events).
- This chunk ends mid-`COpenVRContext::Clear()`; remaining inline implementations and tail definitions are in chunk 2.

### Chunk 2: `chunk-deb2a7c54095-00002-of-00002`

## `sources/gaming/proton/vrclient_x64/openvr_v1.13.10/openvr.h` (CHUNK `chunk-deb2a7c54095-00002-of-00002`)

### Purpose
This chunk defines the public inline startup/shutdown path for OpenVR client usage, wrapping internal init/shutdown entrypoints and enforcing interface-version validation before returning `IVRSystem*`.

### Important Symbols / Configuration
- `VR_InitInternal2(EVRInitError*, EVRApplicationType, const char*)`  
  Internal initializer (likely resolves/loads `vrclient` and sets global token/context).
- `VR_ShutdownInternal()`  
  Internal unload/teardown routine.
- `VR_Init(...)` (inline wrapper)
  - Calls `VR_InitInternal2`.
  - Clears module context via `OpenVRInternal_ModuleContext().Clear()`.
  - Validates interface via `VR_IsInterfaceVersionValid(IVRSystem_Version)`.
  - On mismatch: calls `VR_ShutdownInternal()` and sets `VRInitError_Init_InterfaceNotFound`.
  - Writes final error to caller-provided `peError`.
- `VR_Shutdown()` (inline wrapper) calls `VR_ShutdownInternal()`.
- `COpenVRContext::Clear()` behavior is visible in this chunk: many cached interface pointers are reset to `nullptr` (render models, settings, input, screenshots, debug, etc.), preventing stale pointer reuse.
- Conditional compile boundary: `#endif // OPENVR_INTERFACE_INTERNAL`.

### Dependencies
- OpenVR types/enums/interfaces: `IVRSystem`, `EVRInitError`, `EVRApplicationType`, `IVRSystem_Version`.
- Internal context/token helpers: `VRToken()`, `OpenVRInternal_ModuleContext()`, `VRSystem()`, `VR_IsInterfaceVersionValid(...)`.
- Calling/export macros: `VR_INTERFACE`, `VR_CALLTYPE`.

### Integration Role
This is the central handshake layer between app code and runtime-loaded OpenVR interfaces:
1. Initialize runtime + token.
2. Reset cached interface state.
3. Verify interface ABI/version compatibility.
4. Return typed system interface or fail cleanly with error code.
5. Provide one-call shutdown to invalidate all runtime interfaces.

### Risks
- Interface pointers become invalid after `VR_Shutdown`; caller misuse can cause UAF-style crashes.
- Version check failure path relies on correct `IVRSystem_Version` constant; mismatched headers/runtime will hard-fail init.
- `pStartupInfo` semantics are opaque in this chunk; bad input handling must be audited elsewhere.
- Global/module context and token imply shared mutable state; thread-safety expectations are not shown here.

### Study Notes
- Follow definitions of `VRToken()`, `OpenVRInternal_ModuleContext()`, and `VRSystem()` to understand lifetime/thread model.
- Trace `VR_InitInternal2` implementation for dynamic library discovery/loading and error mapping.
- Confirm whether `ctx.Clear()` before successful interface acquisition can race with concurrent interface calls in multithreaded consumers.
