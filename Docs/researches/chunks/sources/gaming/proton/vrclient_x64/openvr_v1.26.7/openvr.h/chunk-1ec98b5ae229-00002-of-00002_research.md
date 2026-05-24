### CHUNK Notes: `sources/gaming/proton/vrclient_x64/openvr_v1.26.7/openvr.h` (bytes 262144-271020)

**Purpose**
- Implements the inline, module-local OpenVR interface access layer for many subsystems (`IVROverlay`, `IVRInput`, `IVRTrackedCamera`, etc.).
- Provides init/shutdown wrappers (`VR_Init`, `VR_Shutdown`) around internal runtime entry points and interface-version checks.

**Important symbols/configuration**
- `COpenVRContext` getters lazily cache interface pointers via `VR_GetGenericInterface(<Interface>_Version, &eError)`.
- `OpenVRInternal_ModuleContext()` returns a function-static storage block cast to `COpenVRContext` (“bypass zero-init constructor” pattern).
- Global inline accessors (`VRSystem()`, `VRCompositor()`, `VRInput()`, etc.) forward through module context.
- `COpenVRContext::Clear()` nulls all cached interface pointers.
- `VR_InitInternal2`, `VR_ShutdownInternal` are declared as core runtime hooks.
- `VR_Init(...)` flow:
  1. calls `VR_InitInternal2`,
  2. stores token (`VRToken() = ...`),
  3. clears cached context,
  4. validates `IVRSystem_Version`,
  5. returns `VRSystem()` or shuts down with `VRInitError_Init_InterfaceNotFound`.

**Dependencies**
- OpenVR runtime C API functions/types: `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_InitInternal2`, `VR_ShutdownInternal`, `EVRInitError`, `EVRApplicationType`.
- Interface version constants (`IVRSystem_Version`, `IVRInput_Version`, etc.).
- Internal token/check mechanism (`VRToken()`, `CheckClear()`) from elsewhere in this header.

**Integration role**
- This is the “thin binding/cache” layer most callers hit first; it centralizes interface acquisition and lifetime assumptions.
- It decouples callers from direct `VR_GetGenericInterface` calls while keeping ABI-facing code header-inline for consumers like Proton/vrclient integrations.

**Risks / edge cases**
- Getter-local `eError` values are ignored; failures silently become `nullptr` pointers.
- Likely not thread-safe: lazy cache writes/read happen without synchronization.
- `VRIOBuffer()` notably lacks `CheckClear()` (present in most other getters), creating potential stale-pointer risk across re-init cycles.
- `OpenVRInternal_ModuleContext()` uses raw storage + cast; this pattern can be fragile (lifetime/aliasing assumptions).
- `VR_Shutdown()` does not clear cached pointers directly; safety depends on later `CheckClear()` behavior.

**Study notes**
- Track how `CheckClear()` and `VRToken()` are implemented; they are critical to pointer invalidation semantics.
- Confirm whether `VRIOBuffer()` omission is intentional (historical API quirk) or a consistency bug.
- When consuming these accessors, treat returned interfaces as nullable and re-init-sensitive.
