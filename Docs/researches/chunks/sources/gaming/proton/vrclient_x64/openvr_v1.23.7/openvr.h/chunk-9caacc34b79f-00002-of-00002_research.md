### `sources/gaming/proton/vrclient_x64/openvr_v1.23.7/openvr.h` (chunk `262144-269913`)

**Purpose**
- Implements the OpenVR client-side access layer around `COpenVRContext`: lazy-loads and caches typed interface pointers (`IVRSystem`, `IVRCompositor`, `IVRInput`, etc.) via `VR_GetGenericInterface`.
- Provides global inline convenience accessors (`VRSystem()`, `VRCompositor()`, `VRInput()`, …).
- Defines init/shutdown wrapper flow (`VR_Init`, `VR_Shutdown`) around internal runtime entry points.

**Important symbols / configuration**
- `COpenVRContext` getter methods (`VRRenderModels`, `VRSettings`, `VRApplications`, `VRTrackedCamera`, `VRDriverManager`, `VRInput`, `VRIOBuffer`, `VRSpatialAnchors`, `VRDebug`, `VRNotifications`) lazily resolve interfaces using `*_Version` strings.
- `OpenVRInternal_ModuleContext()` uses a static raw buffer cast to `COpenVRContext` (“bypass zero-init constructor”).
- `COpenVRContext::Clear()` nulls all cached interface pointers.
- `VR_InitInternal2(...)` and `VR_ShutdownInternal()` are declared as internal API boundary.
- `VR_Init(...)` flow:
  1. calls `VR_InitInternal2`,
  2. clears cached context,
  3. validates `IVRSystem_Version` with `VR_IsInterfaceVersionValid`,
  4. returns `VRSystem()` or shuts down with `VRInitError_Init_InterfaceNotFound`.
- Conditioned by `#endif // OPENVR_INTERFACE_INTERNAL` region and uses calling/export macros (`VR_INTERFACE`, `VR_CALLTYPE`).

**Dependencies**
- Runtime hooks: `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VRToken`, `VR_InitInternal2`, `VR_ShutdownInternal`.
- Type/constant surface from earlier header content: `EVRInitError`, `EVRApplicationType`, all `IVR*` interfaces, `*_Version` identifiers.

**Integration role**
- This chunk is the central glue from app code to OpenVR runtime interfaces in Proton’s packaged `openvr.h`.
- It standardizes one-module cached access and ensures interface version checks at startup before exposing `IVRSystem`.

**Risks / edge cases**
- Getter-level `eError` is captured but not acted on; callers may receive `nullptr` without structured propagation.
- `OpenVRInternal_ModuleContext()` raw-cast static storage can be fragile (lifetime/aliasing assumptions; constructor bypass by design).
- Thread-safety is not explicit; concurrent first-use of lazy getters may race.
- `VRIOBuffer()` does not call `CheckClear()` while most others do, which may indicate inconsistency.
- After `VR_Shutdown()`, previously cached pointers are invalid; misuse risk if caller retains them.

**Study notes**
- Verify `CheckClear()` semantics in earlier chunk to confirm token/session invalidation behavior.
- Trace `VRToken()` and where token changes trigger cache invalidation.
- Compare interface coverage against OpenVR version docs to detect missing/legacy interfaces.
- If auditing robustness, focus on concurrent access patterns and null/error handling strategy in wrapper callers.
