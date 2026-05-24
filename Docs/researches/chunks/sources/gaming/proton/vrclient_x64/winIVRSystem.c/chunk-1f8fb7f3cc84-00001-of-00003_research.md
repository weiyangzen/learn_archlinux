## Chunk Notes — `sources/gaming/proton/vrclient_x64/winIVRSystem.c` (part 1/3)

### Purpose
- Auto-generated Wine/Proton bridge layer for multiple OpenVR `IVRSystem` interface versions (`003` through start of `012` in this chunk).
- Each method is a thin forwarding shim: package args into `IVRSystem_*_params`, call `VRCLIENT_CALL(...)`, return translated outputs.
- Provides both static vtable objects and dynamically built thunk-based function tables (`*_FnTable`) for dispatch compatibility.

### Important symbols and configuration
- `DEFINE_THISCALL_WRAPPER(...)`: emits x86 thiscall ABI wrappers with explicit stack byte sizes.
- `VRCLIENT_CALL(...)`: core Unix-side dispatch macro to underlying VR client implementation.
- `struct w_iface`: wrapper object carrying `u_iface` handle + vtable pointer.
- `create_*` / `destroy_*`: heap-allocate/free wrapper objects.
- `create_*_FnTable` / `destroy_*_FnTable`: allocate thunk array + synthetic vtable; free via `VirtualFree` + `HeapFree`.
- `WINE_DEFAULT_DEBUG_CHANNEL(vrclient)` and `TRACE(...)`: per-call debug logging.
- `DEFINE_RTTI_DATA0(...)`, `__ASM_VTABLE(...)`: C++ RTTI/vtable metadata for COM-like binary compatibility.
- `get_unix_buffer(...)`: converts returned Unix string pointers for Windows-side use.

### Dependencies
- Internal headers: `vrclient_private.h`, `flatapi.h`.
- Windows/Wine alloc APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- Thunk infra: `alloc_thunks`, `init_thunk`, `struct thunk`.
- ABI/type glue structs: many versioned event/controller/render structs (e.g., `w_VREvent_t_0918`).

### Integration role
- Sits between Windows game code and Unix OpenVR runtime in Proton.
- Maintains strict per-version method order/signature compatibility through:
- versioned function names (`IVRSystem_IVRSystem_00X_*`)
- versioned vtables with exact method sequence
- versioned event/property struct types
- The chunk shows interface evolution:
- `003` includes legacy `LoadRenderModel/FreeRenderModel`.
- `004+` adds `DriverDebugRequest`.
- `005+` adds `GetSortedTrackedDeviceIndicesOfClass`.
- `006+` adds activity/display/firmware APIs.
- `007+` adds `ApplyTransform`.
- `009+` adds quit acknowledgement methods.
- `010+` adds controller role mapping and performance test methods.
- `011` changes `PollNextEvent*` signatures to include explicit event size and uses bounded memcpy staging.

### Risks
- ABI fragility: wrong wrapper stack size, thunk arg count, or vtable slot order would cause hard-to-debug runtime crashes.
- Memory lifecycle coupling: `destroy_*_FnTable` assumes thunk block at `object->vtable[0]`; mismatch in allocation/layout would corrupt frees.
- Versioned struct mismatch risk (especially event structs) can silently corrupt data crossing the boundary.
- `extern` declarations for some methods (e.g., `GetDXGIOutputInfo`) imply split definitions; linkage/order mistakes are possible.
- `011` event copy path reduces overflow risk via `min(uncbVREvent, sizeof(w_pEvent))`, but incorrect caller-provided size can still truncate fields.

### Study notes
- Treat this file as generated ABI glue; manual edits are high-risk and likely overwritten.
- For behavior debugging, inspect `VRCLIENT_CALL` implementation and corresponding Unix-side handlers, not these wrappers first.
- For compatibility regressions, diff vtable order + thunk counts between adjacent versions before inspecting deeper logic.
