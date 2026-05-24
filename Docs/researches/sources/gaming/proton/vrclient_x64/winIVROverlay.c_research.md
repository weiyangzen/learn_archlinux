# Research: sources/gaming/proton/vrclient_x64/winIVROverlay.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/winIVROverlay.c`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00005-of-00006_research.md` |
| 6 | 1310720-1362538 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVROverlay.c/chunk-f276c3ccd5c4-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f276c3ccd5c4-00001-of-00006`

## CHUNK `chunk-f276c3ccd5c4-00001-of-00006`  
**Source:** `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (partial: bytes `0-262144`)

### Purpose
Auto-generated bridge layer for OpenVR `IVROverlay` interfaces on the Wine/Proton side.  
Each method wraps a Windows-facing `thiscall` entrypoint, packs args into a `*_params` struct, calls `VRCLIENT_CALL(...)` to forward into the Unix/OpenVR side, then returns translated results.

### Important symbols / configuration
- `WINE_DEFAULT_DEBUG_CHANNEL(vrclient)`, `TRACE(...)`: per-call diagnostics.
- `DEFINE_THISCALL_WRAPPER(...)`: ABI wrappers for exported methods.
- `VRCLIENT_CALL(...)`: core dispatch macro to backend implementation.
- `struct w_iface` + `u_iface`: Windows wrapper object carrying Unix interface handle.
- `create_*` / `destroy_*`: standard object lifecycle (`HeapAlloc`/`HeapFree`).
- `create_*_FnTable` / `destroy_*_FnTable`: dynamic thunk/vtable mode via `alloc_thunks`, `init_thunk`, `VirtualFree`.
- `DEFINE_RTTI_DATA0`, `__ASM_VTABLE`, `VTABLE_ADD_FUNC`: emits per-version RTTI and vtable layout.
- `get_unix_buffer(...)`: converts backend string return buffers for methods like `GetOverlayErrorNameFromEnum`.

### Versioned API evolution visible in this chunk
- `IVROverlay_001`: base overlay operations + system overlay visibility/process methods.
- `002`: adds color setters/getters, clear texture, dashboard overlay methods.
- `003`: adds overlay key/name/image data + `ShowDashboard`.
- `004`: adds auto-curve distance range APIs.
- `005`: adds focus check + keyboard APIs (`ShowKeyboard`, `GetKeyboardText`, `HideKeyboard`).
- `006`: adds hover/gamepad focus navigation + `ShowKeyboardForOverlay`.
- `007` (partial in this chunk): adds texture color-space APIs; uses `w_Texture_t` form for `SetOverlayTexture`.

### Dependencies
- Internal headers: `vrclient_private.h`, `flatapi.h` (params structs, macros, type versions like `w_VREvent_t_*`).
- Win32/Wine memory APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`.
- External per-version texture handlers declared `extern` (implemented elsewhere), likely due special texture marshaling.

### Integration role
This file is the ABI-stable “glue” between game binaries expecting specific `IVROverlay_xxx` vtables and Proton’s Unix-side VR client dispatch.  
It preserves method order/signatures per version so older/newer apps bind correctly.

### Risks / caveats
- **Generator correctness is critical:** vtable index/order and thunk argument counts must exactly match each interface version.
- **No allocation failure checks:** `HeapAlloc`/`alloc_thunks` results are used directly.
- **Manual-looking count coupling:** thunk counts (`40/42/46/48/52/57...`) must stay synchronized with vtable entries.
- **Cross-version struct drift:** event/texture types differ by version (`w_VREvent_t_092`…`0912`, texture signatures), easy to break if mismatched.
- **Not hand-edit safe:** header explicitly says auto-generated.

### Study notes
- Treat as generated protocol mapping, not business logic.
- To understand behavior changes, diff method sets/signatures across `_001`…`_007`.
- For real runtime semantics, inspect:
  - `VRCLIENT_CALL` backend handlers.
  - external `SetOverlayTexture` implementations.
  - generator templates that emit thunk counts/vtables.

### Chunk 2: `chunk-f276c3ccd5c4-00002-of-00006`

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

### Chunk 3: `chunk-f276c3ccd5c4-00003-of-00006`

## CHUNK Notes — `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (bytes 524288–786432)

### Purpose
This chunk implements the Windows-side `IVROverlay` bridge for multiple OpenVR interface versions (`014`, `016`, `017`, `018`, and start of `019`), forwarding calls into Unix-side implementations via `VRCLIENT_CALL`.  
It contains both:
- C++-style vtable objects (`create_winIVROverlay_IVROverlay_0xx`)
- Flat FnTable/thunk objects (`create_winIVROverlay_IVROverlay_0xx_FnTable`) for ABI compatibility.

### Important Symbols / Configuration
- `DEFINE_THISCALL_WRAPPER(...)`: per-method calling-convention wrappers with explicit stack sizes.
- `VRCLIENT_CALL(IVROverlay_IVROverlay_xxx_Method, &params)`: core cross-boundary dispatch.
- `create_*` / `destroy_*` and `create_*_FnTable` / `destroy_*_FnTable`: object lifecycle for native vtable vs thunked function table.
- `init_thunk(&thunks[i], r, fn, argc, has_float, has_doublelike)`:
  - Encodes arg count and ABI flags.
  - Float-sensitive methods (e.g., color/alpha/texel aspect/width/dual-analog radius) are flagged `TRUE`.
- `__ASM_VTABLE(...)` + `VTABLE_ADD_FUNC(...)`: explicit vtable ordering per interface version.
- `DEFINE_RTTI_DATA0(..., ".?AVIVROverlay@@")`: RTTI metadata for C++ compatibility.
- Event marshaling differences by version:
  - `014`: `w_VREvent_t_106`
  - `017`: `w_VREvent_t_1011`
  - `018`: `w_VREvent_t_1016`
  - Uses `min(uncbVREvent, sizeof(...))` + `memcpy` in/out.

### Dependencies
- Windows APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- Shared bridge machinery/macros/types: `w_iface`, `u_iface`, `thunk`, `alloc_thunks`, `init_thunk`, `VRCLIENT_CALL`, `TRACE`.
- OpenVR/wrapped types: `VRTextureBounds_t`, `HmdMatrix34_t`, `HmdVector2_t`, `HmdRect2_t`, `HmdColor_t`, `VROverlayIntersection*`, `w_Texture_t`, versioned `w_VREvent_t_*`.
- External conversion entrypoints: `extern ... SetOverlayTexture(...)`, `get_unix_buffer(...)`.

### Integration Role
This is a versioned compatibility layer enabling Windows VR clients (running under Proton/Wine) to call Unix SteamVR/OpenVR overlay services.  
It preserves per-version ABI/vtable layout while reusing a common forwarding pattern, so different games targeting different `IVROverlay` versions continue to work.

### Risks / Fragility
- High duplication across versions increases risk of subtle ABI drift.
- Vtable/FnTable index order must match exactly; single misordering breaks binary compatibility.
- Thunk metadata (`argc`, float flags) must stay accurate per method signature.
- `destroy_*_FnTable` assumes thunk memory layout (`VirtualFree(object->vtable[0], ...)`) remains consistent.
- Version-specific event struct swaps are error-prone; wrong struct size/type can corrupt event data.
- API evolution differences (e.g., methods added/removed between `017` and `018`) create mismatch risk if not mirrored everywhere (wrapper, params struct, vtable, thunk table).

### Study Notes
- Track interface evolution by diffing method sets:
  - `014` baseline.
  - `016` adds overlay naming/render-model/overlay-relative transform/message-close capabilities.
  - `017` adds dual-analog transform and newer event struct.
  - `018` keeps dual-analog/newer event struct, with method-set adjustments vs `017`.
- For debugging overlay regressions, first verify:
  1. Correct interface version chosen.
  2. Exact vtable slot alignment.
  3. Correct event struct version in `PollNextOverlayEvent`.
  4. Special-case methods (`SetOverlayTexture`, string returns via `get_unix_buffer`).

### Chunk 4: `chunk-f276c3ccd5c4-00004-of-00006`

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

### Chunk 5: `chunk-f276c3ccd5c4-00005-of-00006`

## `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (chunk `f276c3ccd5c4-00005-of-00006`)

### Purpose
This chunk is the ABI bridge layer for multiple OpenVR `IVROverlay` interface versions (`024` → `028`), mapping Windows-side `__thiscall` methods to Unix-side calls via `VRCLIENT_CALL(...)`. It is mostly generated-style forwarding code plus per-version vtable/thunk construction.

### Important Symbols / Configuration
- `winIVROverlay_IVROverlay_0xx_*` methods:
  - Build `..._params` structs, call `VRCLIENT_CALL`, return `params._ret`.
- `DEFINE_THISCALL_WRAPPER(name, stack_bytes)`:
  - Declares calling-convention wrappers with explicit stack footprint per method.
- `__ASM_VTABLE(...)` + `VTABLE_ADD_FUNC(...)`:
  - Declares version-specific vtable layout/order.
- `create_*` / `destroy_*`:
  - Heap allocation of `w_iface`, assign static vtable and `u_iface`.
- `create_*_FnTable` / `destroy_*_FnTable`:
  - Builds dynamic thunk-backed vtables (`alloc_thunks`, `init_thunk`, heap vtable array).
- `init_thunk(..., arg_count, has_float_args, has_double_wide_float_pattern)`:
  - Encodes per-method call metadata; float-heavy methods are specially flagged.
- `PollNextOverlayEvent` variants:
  - Marshal through versioned event structs (`w_VREvent_t_11030`, `_1168`, `_223`) with size clamping (`min` + `memcpy`).
- `get_unix_buffer(params._ret)`:
  - Used for string return conversion (`GetOverlayErrorNameFromEnum`).
- `extern ...SetOverlayTexture(...)`:
  - Non-inline forwarding path; implemented elsewhere.

### Version-to-Version Deltas Seen Here
- `024`: baseline set; FnTable allocates `78` thunks.
- `025`: adds `SetOverlayTransformProjection`; FnTable `79`.
- `026`: adds `SetOverlayPreCurvePitch`/`GetOverlayPreCurvePitch` and `WaitFrameSync`; FnTable `82`.
- `027`: keeps projection/pre-curve/wait-sync but drops overlay-relative transform get/set entries in this chunk’s vtable; FnTable `80`.
- `028` (partial in chunk): introduces `CreateSubviewOverlay` and `SetSubviewPosition`; implementation is cut off mid-version.

### Dependencies
- Internal bridge/macros: `VRCLIENT_CALL`, `TRACE`, thunk allocator/helpers, RTTI/vtable asm macros.
- Windows APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- OpenVR data types: `HmdMatrix34_t`, `HmdVector2_t`, `HmdRect2_t`, `VRTextureBounds_t`, `VROverlayProjection_t`, etc.
- Cross-boundary interface handles: `w_iface` (Windows wrapper) and `u_iface` (Unix target).

### Integration Role
This file is core glue in Proton’s VR client translation path: games call Windows ABI entrypoints, these wrappers marshal arguments/returns to Unix OpenVR implementation while preserving exact per-version method order/signatures.

### Risks
- High ABI fragility: any wrong vtable order, thunk count, arg count, or wrapper stack size will cause hard-to-debug crashes/corruption.
- Versioned event struct mismatch risk in `PollNextOverlayEvent` despite size clamping (semantic layout mismatches still possible).
- Manual memory lifecycle in thunk tables relies on assumptions (`VirtualFree(object->vtable[0])` points to thunk allocation base).
- Mixed inline/extern method handling (`SetOverlayTexture`) can drift across versions if declarations and implementations diverge.
- Chunk is incomplete for `028`, so full delta validation for that version is not possible yet.

### Study Notes
- Treat this as generated ABI contract code, not business logic.
- When auditing/fixing: verify in lockstep
  1. wrapper declarations (`DEFINE_THISCALL_WRAPPER`),
  2. function implementations,
  3. `__ASM_VTABLE` order,
  4. `init_thunk` indices/count/arg metadata.
- Pay special attention to transition points between versions (`024→025`, `025→026`, `026→027`, `027→028`) where method set changes.

### Chunk 6: `chunk-f276c3ccd5c4-00006-of-00006`

## `sources/gaming/proton/vrclient_x64/winIVROverlay.c` (chunk `f276c3ccd5c4-00006-of-00006`)

### Purpose
This chunk is the tail of the `IVROverlay_028` Win-side wrapper layer. It exposes many overlay operations (visual properties, transforms, input/events, textures, dashboard/keyboard/message overlay APIs), forwards each call through `VRCLIENT_CALL`, then defines the class vtable, thunk-based function-table variant, object lifecycle, and RTTI initialization wiring.

### Important symbols and configuration
- Wrapper methods: `winIVROverlay_IVROverlay_028_*` for most OpenVR overlay entry points.
- Marshaling pattern:
  - Build `IVROverlay_IVROverlay_028_*_params`.
  - Set `.u_iface = _this->u_iface`.
  - `VRCLIENT_CALL(...)`.
  - Return `params._ret` when non-void.
- Special marshaling case:
  - `PollNextOverlayEvent` uses local `w_VREvent_t_223`, clamps `uncbVREvent` with `min(...)`, `memcpy` in/out.
- Vtable/RTTI:
  - `DEFINE_RTTI_DATA0(..., ".?AVIVROverlay@@")`
  - `__ASM_VTABLE(winIVROverlay_IVROverlay_028, ...)` lists 82 methods in strict ABI order.
- Construction/destruction:
  - `create_winIVROverlay_IVROverlay_028` / `destroy_winIVROverlay_IVROverlay_028`.
  - `create_winIVROverlay_IVROverlay_028_FnTable` builds 82 thunks via `init_thunk(...)`.
  - `destroy_*_FnTable` frees thunk memory with `VirtualFree` and heap allocations.
- RTTI init fan-out:
  - `init_winIVROverlay_rtti` calls init for interface versions `001..028` (selected versions) on `x86_64/aarch64`.

### Dependencies
- Internal bridge/runtime: `VRCLIENT_CALL`, `struct w_iface`, `struct u_iface`, thunk allocator/init (`alloc_thunks`, `init_thunk`), RTTI/vtable asm macros.
- Type dependencies: OpenVR structs (`HmdMatrix34_t`, `HmdVector2_t`, `VRTextureBounds_t`, etc.) and wrapper event type `w_VREvent_t_223`.
- Platform APIs: `HeapAlloc/HeapFree`, `GetProcessHeap`, `VirtualFree`, `MEM_RELEASE`, `TRACE`.

### Integration role
This code is the ABI adapter between Windows-callable `IVROverlay` interfaces and the underlying Proton/OpenVR client backend. It ensures method order/signature compatibility for `IVROverlay_028` and provides both direct vtable and thunked function-table forms used by different call paths/consumers.

### Risks
- ABI fragility: method order/count (`82`) must exactly match interface contract; any drift breaks calls.
- Thunk metadata correctness: `init_thunk` arg counts/float flags must match signatures exactly.
- Minimal input validation: pointers/handles are passed through; bad caller inputs propagate to backend.
- Event struct/version coupling: `w_VREvent_t_223` and size clamping prevent overflow, but version mismatch could still truncate semantic fields.
- Memory lifecycle: leaks/crashes possible if `create_*_FnTable` objects are not destroyed with matching destructor.

### Study notes
- Treat this as mostly generated glue; correctness depends on mechanical consistency.
- For debugging, prioritize:
  1. Vtable index alignment with official `IVROverlay_028`.
  2. `init_thunk` signatures/flags for float-heavy methods.
  3. Cross-version RTTI init coverage when adding/removing interface versions.
- `SetOverlayTexture` is declared `extern` here, implying separate custom marshaling logic worth reviewing in earlier chunks.
