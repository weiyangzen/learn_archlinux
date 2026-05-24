# Research: sources/gaming/proton/vrclient_x64/winIVRSystem.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/winIVRSystem.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRSystem.c/chunk-1f8fb7f3cc84-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRSystem.c/chunk-1f8fb7f3cc84-00002-of-00003_research.md` |
| 3 | 524288-651230 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/winIVRSystem.c/chunk-1f8fb7f3cc84-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1f8fb7f3cc84-00001-of-00003`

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

### Chunk 2: `chunk-1f8fb7f3cc84-00002-of-00003`

### `sources/gaming/proton/vrclient_x64/winIVRSystem.c` (chunk `chunk-1f8fb7f3cc84-00002-of-00003`)

**Purpose**
This chunk implements Windows-side `IVRSystem` interface shims for multiple OpenVR ABI versions (`012`, `014`, `015`, `016`, `017`, `019`, `020`, partial `021`). Each method marshals arguments into a versioned params struct and forwards to Unix-side runtime via `VRCLIENT_CALL`.

**Important symbols / configuration**
- `DEFINE_THISCALL_WRAPPER(...)`: creates ABI/calling-convention glue for each method.
- `winIVRSystem_IVRSystem_<ver>_*`: per-version method bodies, mostly thin forwarders.
- `IVRSystem_IVRSystem_<ver>_<Method>_params`: marshaling structs used by `VRCLIENT_CALL`.
- `__ASM_VTABLE(...)`, `VTABLE_ADD_FUNC(...)`, `DEFINE_RTTI_DATA0(...)`: explicit vtable/RTTI layout for COM-like C++ ABI compatibility.
- `create_winIVRSystem_IVRSystem_<ver>` / `destroy_*`: object lifecycle with static vtable.
- `create_*_FnTable` / `destroy_*_FnTable`: dynamic thunk-backed vtable for function-table consumers.
- `init_thunk(..., arg_count, has_ret_ptr, ...)`: per-slot thunk metadata; slot count changes by version (`44`, `45`, `47`, `48`).

**Dependencies**
- Wine/Proton bridge infra: `VRCLIENT_CALL`, `struct w_iface`, `struct u_iface`, thunk allocator/init helpers.
- Win32 memory APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- OpenVR/Wine-translated types: `TrackedDevicePose_t`, `HmdMatrix34_t`, `HmdMatrix44_t`, `w_VREvent_t_*`, `w_VRControllerState001_t`, `w_HiddenAreaMesh_t`, `VkInstance_T`.
- Utility behavior: `min`, `memcpy`, `get_unix_buffer`.

**Integration role**
- Core ABI bridge layer between Windows VR apps and Unix SteamVR/OpenVR implementation.
- Maintains strict per-version method order/signature compatibility through explicit vtable construction.
- Supports both direct vtable object path and thunked function-table path, likely for different client loading patterns.

**Version-evolution observed in this chunk**
- `014`: projection gains `eProjType`; controller/event methods include explicit size parameters and local copy guards.
- `016`: adds `GetOutputDevice`.
- `017`: `GetOutputDevice` signature includes `VkInstance_T *pInstance` (Vulkan-aware).
- `019`: adds `GetArrayTrackedDeviceProperty` and app-state methods (`IsInputAvailable`, `IsSteamVRDrawingControllers`, `ShouldApplicationPause`, `ShouldApplicationReduceRenderingWork`).
- `020`: adds `GetAppContainerFilePaths`, `GetRuntimeVersion`; appears to drop `DriverDebugRequest` from vtable compared with `019`.
- Event struct wrappers evolve (`w_VREvent_t_103` → `106` → `1011` → `1322` → `11030`).

**Risks**
- ABI fragility: any wrong vtable slot order, thunk arg count, or signature drift breaks interop hard.
- Memory/lifetime assumptions: string returns via `get_unix_buffer` may be transient/thread-local.
- Allocation robustness: create paths shown do not visibly check `HeapAlloc`/`alloc_thunks` failures.
- Copy-size semantics: event/controller wrapper copy uses caller-provided sizes clamped by local struct size; wrong external size/type still risks logical corruption.
- Manual repetition across versions increases maintenance and silent divergence risk.

**Study notes**
- Treat this file as generated-or-templated ABI glue; correctness is primarily structural, not algorithmic.
- For debugging, inspect:
  - vtable slot parity against official OpenVR headers per interface version,
  - `init_thunk` arg counts/flags,
  - translated event/controller struct definitions (`w_VREvent_t_*`),
  - version deltas around `GetOutputDevice`, property APIs, and app-lifecycle methods.
- Chunk ends mid-`021` implementation, so full `021` method set/cleanup functions are not visible here.

### Chunk 3: `chunk-1f8fb7f3cc84-00003-of-00003`

## `sources/gaming/proton/vrclient_x64/winIVRSystem.c` (CHUNK `chunk-1f8fb7f3cc84-00003-of-00003`)

### Purpose
This chunk implements late-version `IVRSystem` Windows-side wrappers (`021`, `022`, `023`, `026`) that marshal calls into Unix-side VR client interfaces via `VRCLIENT_CALL`, while preserving per-version ABI/vtable layout.

### Important symbols and configuration
- Wrapper pattern:
  - `DEFINE_THISCALL_WRAPPER(...)` declares stdcall/thiscall ABI shims with explicit stack sizes.
  - `winIVRSystem_IVRSystem_0xx_*` builds a `..._params` struct, sets `.u_iface`, forwards with `VRCLIENT_CALL`, returns `_ret` where needed.
- ABI/version wiring:
  - Per-version vtables via `__ASM_VTABLE(...)` and `VTABLE_ADD_FUNC(...)`.
  - RTTI via `DEFINE_RTTI_DATA0(..., ".?AVIVRSystem@@")`.
- Object lifecycle:
  - `create_winIVRSystem_IVRSystem_0xx` / `destroy_...` for static vtable objects.
  - `create_..._FnTable` / `destroy_..._FnTable` for thunk-generated function tables (`alloc_thunks`, `init_thunk`).
- Version deltas visible here:
  - `021`: includes `ResetSeatedZeroPose`.
  - `022`: no `ResetSeatedZeroPose`; 46-slot thunk table.
  - `023`: adds `PollNextEventWithPoseAndOverlays`.
  - `026`: adds `ComputeDistortionSet`, eye-tracked foveation APIs, `SetSDKVersion`; 51-slot thunk table.
- Safety adaptation:
  - Event/controller state wrappers bound-copy using `min(size, sizeof(local_struct))` + `memcpy`.
  - String-return wrappers pass through `get_unix_buffer(...)`.

### Dependencies
- Internal bridge/macros: `VRCLIENT_CALL`, thunk helpers, RTTI/ASM vtable macros.
- Data types from VR/OpenVR glue: `TrackedDevicePose_t`, `HmdMatrix*`, `w_VREvent_t_223`, `w_VRControllerState001_t`, `w_HiddenAreaMesh_t`, `Distortion*`.
- Platform APIs: `HeapAlloc`, `HeapFree`, `VirtualFree`, `GetProcessHeap`.
- Graphics interop type usage: `VkInstance_T *` in `GetOutputDevice`.
- Arch gating: `init_winIVRSystem_rtti()` initializes many interface RTTIs only on `__x86_64__`/`__aarch64__`.

### Integration role
This is a compatibility spine in Proton’s VR client layer: Windows binaries call `IVRSystem` COM-like methods, these wrappers preserve exact versioned ABI/vtable contracts, and forward to Unix implementations behind `u_iface`.

### Risks
- High maintenance surface: manual per-version duplication increases ABI drift risk.
- Vtable/thunk count mismatch risk (`46/47/51` must stay exact with method lists).
- No allocation failure checks for `HeapAlloc`/`alloc_thunks`/vtable alloc.
- `extern` declarations (`GetDXGIOutputInfo`, `GetOutputDevice`) imply out-of-line coupling; signature drift would break ABI silently.
- Size-clamped `memcpy` avoids overflow but may mask struct layout mismatches (truncation/partial fields).

### Study notes
- Best way to audit is by diffing method order/count across `021 -> 022 -> 023 -> 026`; order is ABI-critical.
- `init_thunk(..., arg_count, returns_struct?, has_float_args?)` flags are key to call correctness; verify especially for matrix-return and distortion methods.
- `init_winIVRSystem_rtti()` at end confirms this file is the centralized registrar for supported `IVRSystem` versions in this bridge.
