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
