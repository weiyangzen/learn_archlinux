## `sources/gaming/proton/vrclient_x64/winIVRCompositor.c` (CHUNK `...00003-of-00003`)

### Purpose
This chunk implements the Win-side wrapper/thunk layer for `IVRCompositor` interface versions `028` (tail end) and `029`, forwarding calls into a unified backend via `VRCLIENT_CALL`. It also wires vtables, FnTable thunk tables, constructors/destructors, and RTTI initialization entries.

### Important symbols / configuration
- `DEFINE_THISCALL_WRAPPER(...)`: declares ABI adapters with explicit stack sizes for many `IVRCompositor_029_*` methods.
- `winIVRCompositor_IVRCompositor_029_*` methods: per-method marshaling into `..._params` structs, then `VRCLIENT_CALL(...)`.
- `extern` method declarations (e.g., `WaitGetPoses`, `Submit`, `SetSkyboxOverride`): implemented elsewhere (likely assembly/special ABI paths), but part of vtable surface.
- `__ASM_VTABLE(winIVRCompositor_IVRCompositor_029, ...)`: authoritative method order for interface vtable layout.
- `create_winIVRCompositor_IVRCompositor_029(...)` vs `create_..._FnTable(...)`:
  - direct vtable object points to static vtable symbol.
  - FnTable object allocates `thunks` + heap vtable of function pointers.
- `init_thunk(..., argc, has_float_args, has_doublewide?)`: per-method thunk metadata; notable special flags:
  - `FadeToColor`: `(TRUE, TRUE)`
  - `FadeGrid`: `(TRUE, FALSE)`
- `destroy_*_FnTable`: releases thunk memory with `VirtualFree(object->vtable[0], ...)`, then heap frees.
- `init_winIVRCompositor_rtti(base)`: registers RTTI init for versions `005..029` (with gaps), gated on `__x86_64__ || __aarch64__`.

### Dependencies
- Windows memory APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- Internal bridge/runtime macros and types: `VRCLIENT_CALL`, `TRACE`, `w_iface`, `u_iface`, `thunk`, `alloc_thunks`, `init_thunk`.
- OpenVR/VR types: `TrackedDevicePose_t`, `w_Texture_t`, `VRTextureBounds_t`, `VkPhysicalDevice_T`, compositor timing/stats structs, etc.
- Architecture-specific RTTI/vtable assembly macros: `DEFINE_RTTI_DATA0`, `__ASM_BLOCK_BEGIN`, `__ASM_VTABLE`.

### Integration role
- Acts as a compatibility boundary between Windows ABI-facing consumers and Proton/VR client backend ABI.
- Preserves strict method order/count per OpenVR interface version:
  - `IVRCompositor_028_FnTable`: 52 entries.
  - `IVRCompositor_029_FnTable`: 53 entries (adds `GetSubmitTexture` in slot 5 path for v029 surface).
- Provides both C++-style vtable objects and C FnTable-style objects, likely serving different caller linkage styles.

### Risks
- Vtable/thunk index drift: any mismatch between `__ASM_VTABLE` order, `init_thunk` order, and OpenVR spec causes hard ABI breakage.
- Thunk arg/flag mismatches (`argc`, float flags) can corrupt calls silently.
- Manual memory ownership in `*_FnTable` teardown depends on `object->vtable[0]` pointing to thunk allocation base; fragile if allocation strategy changes.
- `extern` implementations must stay ABI-consistent with declared wrappers; split definitions increase maintenance risk.

### Study notes
- Validate `029` delta versus `028` carefully (`GetSubmitTexture` addition and total count change).
- Treat this file as generated/mechanical glue: review via interface-version diffing and slot mapping, not by individual business logic.
- For debugging compositor issues, inspect call path: wrapper method -> params struct -> `VRCLIENT_CALL` dispatch -> backend implementation.
