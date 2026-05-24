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
