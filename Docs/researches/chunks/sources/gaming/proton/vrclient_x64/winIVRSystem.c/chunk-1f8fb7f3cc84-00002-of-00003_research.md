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
