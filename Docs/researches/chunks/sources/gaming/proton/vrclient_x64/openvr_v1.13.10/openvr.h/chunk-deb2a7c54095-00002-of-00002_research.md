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
