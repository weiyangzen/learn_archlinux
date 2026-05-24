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
