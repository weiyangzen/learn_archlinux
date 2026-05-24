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
