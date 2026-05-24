## CHUNK Notes: `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (bytes `786432-1048576`)

### Purpose
This chunk implements Windows-side COM-like wrappers for multiple OpenVR `IVROverlay` interface versions (`019`, `020`, `021`, `022`, start of `024`) in Proton’s `vrclient` bridge.  
Each method packs arguments into a `*_params` struct and forwards via `VRCLIENT_CALL(...)` to the Unix-side implementation.

### Important symbols and configuration
- `DEFINE_THISCALL_WRAPPER(name, stack_size)`: generates stdcall/thiscall ABI entry wrappers with explicit stack size.
- Per-method bridge functions like `winIVROverlay_IVROverlay_022_SetOverlayColor(...)`:
  - Build `IVROverlay_IVROverlay_xxx_*_params`
  - Assign `_this->u_iface`
  - `VRCLIENT_CALL(...)`
  - Return `params._ret` (or void).
- `get_unix_buffer(params._ret)`: used for string-returning methods (`GetOverlayErrorNameFromEnum`).
- `PollNextOverlayEvent` special handling:
  - Uses local `w_VREvent_t_1322`
  - Clamps `uncbVREvent` to struct size
  - Copies in/out via `memcpy`.
- Vtable/RTTI assembly:
  - `DEFINE_RTTI_DATA0(...)`
  - `__ASM_VTABLE(... VTABLE_ADD_FUNC(...))`
- Object lifecycle:
  - `create_winIVROverlay_IVROverlay_xxx` / `destroy_*`
  - `create_*_FnTable` builds thunked vtable dynamically (`alloc_thunks`, `init_thunk`)
  - `destroy_*_FnTable` frees thunk memory with `VirtualFree` and heap allocations.

### Version evolution seen in this chunk
- `019`: includes `SetHighQualityOverlay/GetHighQualityOverlay`, gamepad focus/neighbor APIs, and auto-curve distance range APIs.
- `020`: largely similar but with a reduced method set vs `019` (no high-quality overlay methods in vtable/thunk layout).
- `021`: introduces `Set/GetOverlayCurvature` (replacing prior auto-curve distance range), and no gamepad focus/neighbor methods in shown vtable.
- `022`: adds cursor/haptics-related APIs (`SetOverlayTransformCursor`, `TriggerLaserMouseHapticVibration`, `SetOverlayCursor*`), keeps curvature model, includes `GetOverlayFlags` earlier in ordering.
- `024`: begins with wrapper declarations similar to `022`; chunk ends mid-function, so full delta is not visible here.

### Dependencies
- Internal bridge/runtime helpers: `VRCLIENT_CALL`, thunk system (`alloc_thunks`, `init_thunk`), RTTI/vtable ASM macros.
- Windows APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- Shared OpenVR/Wine bridge types: `w_iface`, `u_iface`, `w_Texture_t`, `w_VREvent_t_1322`, `HmdMatrix34_t`, `VRTextureBounds_t`, etc.
- Utility macros/functions: `TRACE`, `min`, `memcpy`, `get_unix_buffer`.

### Integration role
This file is a core ABI adaptation layer between Windows OpenVR clients and Unix-side VR runtime code.  
It ensures per-version method ordering/signatures match expected binary interfaces while normalizing calls through a single dispatch path (`VRCLIENT_CALL`).

### Risks and maintenance concerns
- High ABI fragility: wrong vtable order, stack size in `DEFINE_THISCALL_WRAPPER`, or thunk arg count/float flags can silently break calls.
- Version drift risk: large near-duplicate blocks across versions are easy to desynchronize.
- Memory lifecycle coupling: dynamic FnTable path depends on correct thunk allocation/free discipline.
- Event marshaling risk: `PollNextOverlayEvent` truncation logic is defensive, but struct-version mismatch can still lose fields.
- External special-cased methods (`extern ... SetOverlayTexture`) indicate split implementation paths that must stay consistent.

### Study notes
- Treat each `IVROverlay_xxx` block as generated ABI contract code; diff versions by:
  - wrapper list order,
  - `__ASM_VTABLE` order,
  - `create_*_FnTable` thunk count and `init_thunk` signatures.
- For debugging call corruption, check three places first:
  - `DEFINE_THISCALL_WRAPPER` stack bytes,
  - `init_thunk(..., arg_count, float_arg_flags...)`,
  - corresponding `*_params` struct field layout.
- Chunk is partial (ends during `IVROverlay_024`), so full `024` behavior should be confirmed in the next chunk.
