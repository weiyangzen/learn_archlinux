## CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v2.0.10/openvr.h` (bytes 262144-276145)

### Purpose (in this chunk)
Defines the public OpenVR runtime entrypoints and the inline module-context helper layer used after init:
- lifecycle/API discovery (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`, etc.)
- lazy interface accessors via `COpenVRContext`
- compatibility typedef aliases for older SDK naming
- final `VR_Init` wrapper behavior around `VR_InitInternal2`

### Important symbols/config
- `IVRDebug_Version = "IVRDebug_001"`: interface version string for debug interface lookup.
- `VR_Init(...)` / `VR_Shutdown()`: main inline lifecycle wrappers.
- `VR_IsHmdPresent`, `VR_IsRuntimeInstalled`, `VR_GetRuntimePath`: runtime presence/probing.
- `VR_GetGenericInterface(const char*, EVRInitError*)`: central dynamic interface resolver.
- `VR_GetInitToken()`: token used to detect runtime reinit/reload.
- `VRToken()` static: module-level cached token.
- `COpenVRContext`:
  - stores cached pointers for many interfaces (`IVRSystem`, `IVRCompositor`, `IVRInput`, etc.)
  - `CheckClear()` resets cache when init token changes.
  - per-interface getters lazily call `VR_GetGenericInterface`.
  - `Clear()` nulls all cached pointers.
- `OpenVRInternal_ModuleContext()`: returns a static storage-backed `COpenVRContext` instance via cast.
- `VR_InitInternal2` / `VR_ShutdownInternal`: lower-level exported lifecycle calls used by wrappers.
- Preprocessor guard: this block is excluded when `OPENVR_INTERFACE_INTERNAL` is defined.

### Dependencies and coupling
- Depends on previously declared interface types and version constants (`IVRSystem_Version`, `IVRInput_Version`, etc.).
- Relies on runtime-provided generic interface factory semantics.
- Coupled to token-based invalidation (`VR_GetInitToken`) to avoid stale interface pointers across reinit.

### Integration role
This is the convenience layer most consumers use:
1. call `VR_Init`
2. get typed interfaces through `VRSystem()`, `VRCompositor()`, `VRInput()`, etc.
3. call `VR_Shutdown` when done

It centralizes lazy loading and cache invalidation logic so callers do not repeatedly resolve interfaces manually.

### Risks / pitfalls
- Interface pointers become invalid after shutdown; misuse can lead to UAF-style bugs.
- Getter methods generally ignore `EVRInitError` from `VR_GetGenericInterface`; failures surface as null pointers with little local diagnostics.
- `OpenVRInternal_ModuleContext()` uses raw static storage + cast (“bypass zero-init constructor” comment): safe only if layout/initialization assumptions hold.
- Thread-safety is not explicit; concurrent init/shutdown/getter access may race in consumers.
- `VRIOBuffer()` in this chunk lacks `CheckClear()` (unlike most getters), so behavior differs and may retain stale pointer if token changes.

### Study notes
- Treat `VR_GetInitToken` + `CheckClear` as the key resilience mechanism.
- Track interface version-string constants carefully; mismatch triggers `VRInitError_Init_InterfaceNotFound`.
- For robust integrations, add null checks and external error logging around interface acquisition, since inline getters are lightweight and mostly silent.
