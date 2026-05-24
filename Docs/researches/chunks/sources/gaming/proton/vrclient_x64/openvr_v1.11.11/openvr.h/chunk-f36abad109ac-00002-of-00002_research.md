## Chunk `chunk-f36abad109ac-00002-of-00002` (`openvr.h`, partial tail)

### Purpose
This chunk is the tail end of OpenVR init/shutdown inline helpers (inside the `vr` namespace, under `OPENVR_INTERFACE_INTERNAL` guards). It finalizes initialization flow and exposes a simple shutdown entrypoint.

### Important symbols / configuration
- `VRInitInternal2(...)` (truncated in chunk as `ernal2(...)`): internal init call producing `eError`.
- `COpenVRContext &ctx = OpenVRInternal_ModuleContext(); ctx.Clear();`: resets cached module context before interface fetch.
- `VRInitError_None`, `VRInitError_Init_InterfaceNotFound`: init status handling.
- `VR_IsInterfaceVersionValid(IVRSystem_Version)`: runtime ABI/version gate before returning `VRSystem()`.
- `VR_ShutdownInternal()`: called both on explicit shutdown and init failure path.
- `VR_Shutdown()`: public inline wrapper; comment warns all interface pointers become invalid afterward.

### Dependencies
- Internal OpenVR runtime loader/state (`VRInitInternal2`, `VR_ShutdownInternal`, module context API).
- System interface version constant `IVRSystem_Version`.
- `VRSystem()` accessor and error enum definitions from earlier in `openvr.h`.

### Integration role
Acts as a defensive bridge between app-facing startup/shutdown and runtime internals:
- Initialize runtime.
- Clear module context.
- Validate required `IVRSystem` interface version.
- Fail fast with cleanup if ABI mismatch.
- Return `IVRSystem*` only on valid init.

### Risks
- ABI/version drift: if `IVRSystem_Version` mismatches runtime, init deliberately fails.
- Lifecycle misuse: any retained interface pointer after `VR_Shutdown()` is invalid (use-after-shutdown risk).
- Context reset ordering is critical; reordering could leak stale interface state.

### Study notes
- This is a partial tail chunk; key definitions are outside this excerpt.
- For full understanding, cross-read earlier declarations of:
  - `VR_Init(...)` / `VRInitInternal2(...)`
  - `COpenVRContext` and `OpenVRInternal_ModuleContext()`
  - `VRSystem()` and interface version constants.
