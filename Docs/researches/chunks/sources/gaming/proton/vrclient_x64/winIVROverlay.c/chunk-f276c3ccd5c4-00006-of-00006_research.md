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
