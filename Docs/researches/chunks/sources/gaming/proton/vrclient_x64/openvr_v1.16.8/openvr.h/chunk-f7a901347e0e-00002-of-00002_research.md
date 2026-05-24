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
