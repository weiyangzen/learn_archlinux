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
