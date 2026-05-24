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
