# Research: sources/gaming/proton/vrclient_x64/winIVRCompositor.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/winIVRCompositor.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRCompositor.c/chunk-d0c32e3f8fd6-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRCompositor.c/chunk-d0c32e3f8fd6-00002-of-00003_research.md` |
| 3 | 524288-568889 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRCompositor.c/chunk-d0c32e3f8fd6-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d0c32e3f8fd6-00001-of-00003`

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

### Chunk 2: `chunk-d0c32e3f8fd6-00002-of-00003`

## Chunk `chunk-d0c32e3f8fd6-00002-of-00003` — `sources/gaming/proton/vrclient_x64/winIVRCompositor.c`

### Purpose
This chunk is the mid-section of a generated compatibility bridge for `IVRCompositor` interface versions (`018` tail, then `019`, `020`, `021`, `022`, `024`, `026`, `027`, and start of `028`).  
It implements Windows-callable wrappers that marshal arguments into `*_params` structs and forward to backend calls via `VRCLIENT_CALL`.

### Important symbols and configuration
- Calling/bridge macros:
  - `DEFINE_THISCALL_WRAPPER(...)` for ABI/calling-convention glue.
  - `VRCLIENT_CALL(...)` as the core dispatch into backend (`u_iface` side).
  - `__ASM_VTABLE(...)`, `VTABLE_ADD_FUNC(...)`, `DEFINE_RTTI_DATA0(...)` for class/vtable/RTTI layout.
- Object lifecycle/factories:
  - `create_winIVRCompositor_IVRCompositor_0xx` / `destroy_...`
  - `create_..._FnTable` / `destroy_..._FnTable`
  - FnTable path allocates dynamic thunks: `alloc_thunks(N)`, `init_thunk(...)`, heap-allocated vtable.
- Memory APIs:
  - `HeapAlloc`, `HeapFree`, `VirtualFree`.
- Version-specific thunk counts (from this chunk):
  - `018: 38`, `019: 40`, `020: 41`, `021: 43`, `022: 46`, `024: 48`, `026: 51`, `027: 51`, `028: 52` (partial shown).

### API evolution visible in this chunk
- `019`: adds Vulkan extension query methods.
- `020`: adds `ReleaseMirrorTextureD3D11`.
- `021`: adds explicit timing APIs (`SetExplicitTimingMode`, `SubmitExplicitTimingData`).
- `022`: adds motion smoothing/loading state queries.
- `024`: adds stage override APIs (`SetStageOverride_Async`, `ClearStageOverride`).
- `026`: adds benchmark/prediction APIs (`GetCompositorBenchmarkResults`, `GetLastPosePredictionIDs`, `GetPosesForFrame`).
- `028`: adds `SubmitWithArrayIndex`; timing/cumulative structs continue evolving (`w_Compositor_FrameTiming_251`, `Compositor_CumulativeStats_1267` in nearby versions).

### Dependencies
- Internal bridge infrastructure: `w_iface`, `u_iface`, thunk allocator/init, RTTI/vtable assembly macros.
- Graphics/VR types crossing ABI boundary:
  - D3D11 resource/view pointers
  - GL texture IDs/shared handles
  - Vulkan `VkPhysicalDevice_T`
  - OpenVR pose/timing/stats structs (`TrackedDevicePose_t`, `w_Compositor_FrameTiming_*`, `Compositor_CumulativeStats_*`, etc.).

### Integration role
This file is the Windows-side ABI adapter in Proton’s VR client layer.  
It preserves per-version OpenVR interface shape while forwarding all behavior to a unified backend interface handle (`u_iface`), enabling app compatibility across multiple SteamVR/OpenVR compositor versions.

### Risks
- High duplication risk: vtable order/count must exactly match interface version; one index mismatch can break ABI hard.
- Type/signature drift across versions (e.g., timing structs, stats structs, `SetExplicitTimingMode` argument type changes) can cause subtle memory/ABI corruption.
- FnTable destroy assumes `object->vtable[0]` points to `VirtualFree`-managed thunk memory.
- Minimal validation in wrappers (no null checks/size guards locally); relies on backend correctness.
- Many functions are `extern` in this chunk, so correctness depends on matching implementations elsewhere.

### Study notes
- Treat this as generated code; verify generator/source-of-truth rather than hand-editing wrappers.
- When auditing a version bump, diff:
  - wrapper declarations
  - `__ASM_VTABLE` order
  - `init_thunk` sequence/count
  - struct type substitutions (`FrameTiming`, `CumulativeStats`).
- This chunk ends mid-`028` FnTable init; final completeness must be confirmed in the next chunk.

### Chunk 3: `chunk-d0c32e3f8fd6-00003-of-00003`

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
