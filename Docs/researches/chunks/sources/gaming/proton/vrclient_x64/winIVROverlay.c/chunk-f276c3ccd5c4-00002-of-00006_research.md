## CHUNK Notes: `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (bytes 262144–524288)

### Purpose
This chunk implements a large part of the Windows-side `IVROverlay` bridge for multiple OpenVR interface versions (`007` tail, `008`, `010`, `011`, `012`, start of `013`).  
Pattern: each method packs args into a versioned `*_params` struct, calls `VRCLIENT_CALL(...)` into Unix-side code, then returns/copies outputs.

### Important symbols and configuration
- Core bridge macros/helpers:
  - `DEFINE_THISCALL_WRAPPER(...)` (declares thiscall ABI wrappers with explicit stack sizes)
  - `VRCLIENT_CALL(...)` (cross-boundary invocation)
  - `__ASM_VTABLE`, `VTABLE_ADD_FUNC`, `DEFINE_RTTI_DATA0` (vtable/RTTI emission)
  - `create_*`, `destroy_*`, `create_*_FnTable`, `destroy_*_FnTable`
  - `alloc_thunks`, `init_thunk`
- Memory lifecycle:
  - object + vtable allocated with `HeapAlloc`
  - thunk code region released via `VirtualFree(object->vtable[0], ..., MEM_RELEASE)` in `destroy_*_FnTable`
- Versioned event marshaling:
  - `010`: `w_VREvent_t_0918`
  - `011`: `w_VREvent_t_0918`
  - `012`: `w_VREvent_t_101`
  - `013`: `w_VREvent_t_103`
  - Uses `uncbVREvent = min(uncbVREvent, sizeof(w_pEvent))` + `memcpy` in/out.
- FnTable sizes grow with API surface:
  - `008`: 60
  - `010`: 63
  - `011`: 67
  - `012`: 68
  - `013`: 73 (initialization shown partially at end of chunk)

### API evolution visible in this chunk
- `008`: baseline overlay/dashboard/keyboard set.
- `010`: adds tracked-device-component transform methods + `GetPrimaryDashboardDevice`.
- `011`: adds rendering PID and native texture access/release.
- `012`: adds `GetOverlayTextureSize`.
- `013`: adds `Set/GetOverlayTexelAspect`, `Set/GetOverlaySortOrder`, `SetOverlayIntersectionMask`.

### Dependencies
- Windows APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- C runtime: `memcpy`, `min`.
- OpenVR-related structs/enums: `HmdMatrix34_t`, `HmdVector2_t`, `HmdRect2_t`, `VRTextureBounds_t`, `VROverlayIntersection*`, `w_Texture_t`, versioned `w_VREvent_t_*`.
- External per-version texture setter implementations are declared `extern` (not defined in this chunk).

### Integration role
This is a compatibility shim in Proton’s VR client layer:
- Presents Windows C++-style `IVROverlay` vtables to Windows binaries.
- Translates calls/ABI/details to Unix-side VR implementation.
- Preserves multiple historical interface versions simultaneously.

### Risks
- High drift risk from repetitive manual boilerplate:
  - mismatch between wrapper stack size, params struct, vtable order, thunk arg-count.
- `destroy_*_FnTable` assumes `object->vtable[0]` is the thunk allocation base.
- Event copy/truncation logic may hide struct-layout/version mismatches if wrong event type is wired.
- `init_thunk(..., TRUE, ...)` flags (used on float-heavy methods) are correctness-critical; mis-flagging would break calling convention marshalling.

### Study notes
- For auditing, compare each version’s method order in:
  1. `DEFINE_THISCALL_WRAPPER` list
  2. function definitions
  3. `__ASM_VTABLE` entries
  4. `init_thunk` indices/count  
  Any mismatch is likely a hard ABI bug.
- This chunk ends mid-`create_winIVROverlay_IVROverlay_013_FnTable`; remaining entries are in later chunks.
