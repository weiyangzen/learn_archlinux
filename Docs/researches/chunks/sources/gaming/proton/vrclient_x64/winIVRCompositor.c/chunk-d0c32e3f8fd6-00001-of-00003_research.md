## `sources/gaming/proton/vrclient_x64/winIVRCompositor.c` (chunk `00001/00003`)

### Purpose
Auto-generated ABI bridge for OpenVR `IVRCompositor` interfaces (versions `005` through partial `018`) in Proton/Wine x64.  
Each wrapper converts Windows-side `thiscall` method invocations on `w_iface` into `VRCLIENT_CALL(...)` on the Unix-side `u_iface`.

### Important symbols and structure
- `DEFINE_THISCALL_WRAPPER(...)`: emits calling-convention trampolines with explicit stack sizes.
- Per-method wrapper pattern:
  - build `IVRCompositor_IVRCompositor_xxx_<Method>_params`
  - set `.u_iface = _this->u_iface`
  - `TRACE(...)`
  - `VRCLIENT_CALL(...)`
  - return `params._ret` when needed.
- Versioned vtable construction:
  - static vtables via `__ASM_VTABLE(...)`
  - dynamic thunk tables via `create_*_FnTable()` + `init_thunk(...)`.
- Lifetime helpers:
  - `create_*`/`destroy_*`
  - `create_*_FnTable`/`destroy_*_FnTable` (with `VirtualFree` + `HeapFree`).
- RTTI stubs: `DEFINE_RTTI_DATA0(..., ".?AVIVRCompositor@@")`.

### API evolution visible in this chunk
- `005`: early compositor API incl. overlays/gamma/vsync/tracking.
- `006-007`: scene-focus and renderability methods; `Submit` signature evolves.
- `008`: skybox override, mirror window control, image dump, post-present handoff.
- `009-011`: transition to `w_Texture_t`-based submit/skybox forms.
- `012-014`: low-resource hinting, interleaved reprojection control, reconnect/suspend rendering.
- `015-016`: cumulative stats + mirror texture interop (`D3D11`/`GL`) and GL shared texture lock/unlock.
- `017`: batched frame timings (`GetFrameTimings`).
- `018` (partial in this chunk): fade/grid state query additions (`GetCurrentFadeColor`, `GetCurrentGridAlpha`).

### Dependencies
- Headers: `vrclient_private.h`, `flatapi.h`, plus std headers.
- Wine runtime facilities: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE`, `FIXME`, `HeapAlloc/HeapFree`, `VirtualFree`.
- Thunk infra: `alloc_thunks`, `init_thunk`, `struct thunk`.
- Strong coupling to generated param structs and flat API IDs from other generated headers.

### Integration role
Core compatibility layer between game/OpenVR calls and Proton’s Unix-side VR client backend.  
Maintains per-interface-version binary compatibility by preserving exact vtable order, method signatures, and marshalling layouts.

### Risks
- ABI fragility: vtable order/count mismatches would break calls catastrophically.
- Struct/version drift risk (e.g., frame timing struct variants per interface version).
- `extern` methods (e.g., several `Submit`, `WaitGetPoses`, skybox methods) hide complex marshalling elsewhere; bugs may span files.
- One explicit gap: `IVRCompositor_007_Submit` logs `FIXME` for `TextureType_DirectX`.
- Auto-generated file: manual edits are non-durable/regeneration-prone.

### Study notes
- Treat this file as dispatch scaffolding, not business logic.
- For behavior/debugging, trace:
  1. the `extern` wrappers implemented in sibling files,
  2. `VRCLIENT_CALL` machinery,
  3. generated param struct definitions in flat API headers.
- Chunk ends mid-`IVRCompositor_018` vtable block; remaining symbols likely continue in next chunk.
