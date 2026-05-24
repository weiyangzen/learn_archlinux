# Research: sources/gaming/wine/dlls/win32u/ntuser_private.h

Source group: `group-019637-697c887f32e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/win32u/message.c`

- **Purpose:** Core Win32 message pipeline in `win32u`: send/post/peek/get/dispatch, cross-thread and cross-process marshaling, hooks, input translation, and wait/queue orchestration.
- **Important symbols/configuration:** `MAX_WINPROC_RECURSION`, `MAX_PACK_COUNT`, `QS_INTERNAL`; `message_pointer_flags` + `is_pointer_message()` gate pointer-bearing messages; packed wire structs (`packed_*`) and `pack_message()/unpack_message()/pack_reply()/unpack_reply()`; `user_message_size()/pack_user_message()/copy_user_result()` for client callback buffers.
- **Dependencies:** Heavy coupling to Wine server request APIs (`SERVER_START_REQ` flows), `KeUserModeCallback`, window/thread internals from `ntuser_private.h`, IME (`ImmProcessKey`, `ImmTranslateMessage`), driver hooks (`user_driver->...`), and DPI/context helpers.
- **Integration role:** Bridges app-facing User32 semantics to Wine server queues and cross-process transport; central point where hardware events become Win32 `MSG` and where hook chains/callbacks are invoked.
- **Risks:** Very high complexity and reentrancy surface; large message-switch packing logic is easy to desync between pack/unpack/reply paths; multiple `FIXME` unsupported message families (HDC/HFONT/HICON-containing messages) can cause app incompatibility; pointer truncation (`unpack_ptr`) may silently zero invalid cross-bitness pointers.
- **Study notes:** Trace these paths first: `NtUserGetMessage`/`NtUserPeekMessage` -> `peek_message` -> `process_hardware_message`/send-msg branches; then `process_message` -> inter-thread queue send/reply; then ANSI/W conversion path `call_messageAtoW`.

## `sources/gaming/wine/dlls/win32u/ntgdi_private.h`

- **Purpose:** Internal GDI private header defining core objects (`DC`, `BITMAPOBJ`, region/font structs), driver stack helpers, and cross-module function contracts.
- **Important symbols/configuration:** `DC` struct (physdev stack, clip/meta/vis regions, selected objects, transforms), `gdi_obj_header` lifecycle flags (`selcount`, `deleted`, `system`), `GET_DC_PHYSDEV`, `pop_dc_driver()/find_dc_driver()`, bitmap/DIB helpers (`get_dib_stride`, `get_dib_info_size`), region helpers (`region_find_pt`), null driver entry points.
- **Dependencies:** Shared by many win32u GDI units (`bitblt`, `dib`, `font`, `region`, `driver`, `dce`, etc.); relies on `win32u_private.h` types and PHYSDEV driver-function tables.
- **Integration role:** Structural backbone for internal GDI object model and rendering pipeline layering (null driver + real drivers); unifies ABI between modules without exposing to public headers.
- **Risks:** Large mutable internal structs can create tight coupling and fragile invariants; several helpers explicitly assume “sanitized” `BITMAPINFO`; misuse of driver-chain helpers can leak/misorder physdev layers.
- **Study notes:** Build a mental model around handle lifecycle (`alloc_gdi_handle`/`GDI_GetObjPtr`/`GDI_ReleaseObj`) and DC driver stack transitions before reading rendering code.

## `sources/gaming/wine/dlls/win32u/ntuser_private.h`

- **Purpose:** Internal USER subsystem header for window/thread state, flags, and private cross-module APIs used by message/window/class/IME/clipboard/opengl/vulkan code.
- **Important symbols/configuration:** `WND` struct (style/exstyle/text/proc/rects/surface/drawables/extra bytes), `WIN_*` flags, sentinel pointers (`WND_OTHER_PROCESS`, `WND_DESKTOP`, `OBJ_OTHER_PROCESS`), `user_thread_info` (queue handles, message/hook recursion state, message metadata, IME/layout state), `is_broadcast()` helper.
- **Dependencies:** Includes `ntuser.h`, shell headers, Wine list/Vulkan headers; declares services implemented across USER modules (`class.c`, `window.c`, `message.c`, `imm.c`, etc.).
- **Integration role:** Private contract layer binding USER internals together; `message.c` directly depends on these thread/window structures and function declarations.
- **Risks:** High shared-state coupling across modules and threads; sentinel-pointer conventions require strict caller discipline; variable-sized window extra storage (`wExtra[1]`) implies careful allocation/layout handling.
- **Study notes:** Follow ownership APIs (`get_win_ptr`/`release_win_ptr`, user handle alloc/free) and thread-local `user_thread_info` usage patterns to understand correctness constraints.

