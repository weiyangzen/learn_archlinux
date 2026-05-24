## Chunk Notes: `openvr.h` (openvr v1.12.5, bytes 262144–263568)

### Purpose
This chunk defines the internal OpenVR client bootstrap/teardown path:
- Clears cached interface pointers in the module context.
- Initializes the runtime (`VR_InitInternal2`) and validates `IVRSystem` interface version.
- Exposes public inline wrappers `VR_Init(...)` and `VR_Shutdown()`.

### Important Symbols / Configuration
- `VR_InitInternal2(EVRInitError*, EVRApplicationType, const char*)`  
  Internal initializer that locates/starts `vrclient.dll`.
- `VR_ShutdownInternal()`  
  Internal unload/cleanup routine.
- `VR_Init(...)` (inline wrapper)  
  Calls internal init, clears context, validates `IVRSystem_Version`, returns `IVRSystem*` or `nullptr`.
- `VR_Shutdown()` (inline wrapper)  
  Calls internal shutdown; invalidates previously acquired interface pointers.
- `OpenVRInternal_ModuleContext().Clear()`  
  Resets cached subsystem pointers (`m_pVRSettings`, `m_pVRApplications`, `m_pVRInput`, etc.) to `nullptr`.
- Compile-time guard: `#endif // OPENVR_INTERFACE_INTERNAL` indicates this block is gated for internal-interface mode.
- ABI/config macros used: `VR_INTERFACE`, `VR_CALLTYPE`.

### Dependencies
- OpenVR core types/interfaces: `IVRSystem`, `EVRInitError`, `EVRApplicationType`, `IVRSystem_Version`.
- Internal helpers/functions not defined in this chunk: `VRToken()`, `OpenVRInternal_ModuleContext()`, `VR_IsInterfaceVersionValid()`, `VRSystem()`.
- External runtime dependency: `vrclient.dll` active installation/loadability.

### Integration Role
This is the entry/exit control point for consumers that need a valid `IVRSystem` handle.  
It bridges:
1. runtime loading/token setup,
2. context cache reset,
3. interface version gate,
4. error reporting and safe shutdown fallback.

### Risks / Edge Cases
- Interface mismatch path: init may succeed but still force shutdown if `IVRSystem_Version` is invalid.
- Lifetime risk: all interface pointers become invalid after `VR_Shutdown()`.
- Error handling nuance: if `peError == nullptr`, caller loses explicit error code and must infer from null return.
- Potential global-state/threading concerns around `VRToken()` and shared module context (not assessable fully from this chunk).

### Study Notes
- Initialization sequence to remember: `VR_InitInternal2` -> `ctx.Clear()` -> version check -> `VRSystem()` or forced `VR_ShutdownInternal()`.
- The explicit version validation is a compatibility guard between headers and loaded runtime.
- The `pStartupInfo` argument is passed through untouched; behavior depends on runtime implementation not shown here.
