# Research: sources/graphics/wlroots/backend/x11/input_device.c

Source group: `group-022277-7658633eed88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/backend/x11/backend.c`
- **Purpose**: Core X11 backend bootstrap and teardown for wlroots. It creates the XCB connection, validates required X11 extensions, wires Wayland event-loop integration, and dispatches X11/XInput/Present events.
- **Important symbols/config**:
  - `formats[]`, `x11_format_from_depth()`: maps X11 depth to DRM formats (`XRGB8888`, `ARGB8888`).
  - `backend_impl` (`start`, `destroy`, `get_drm_fd`) and `wlr_backend_is_x11()`.
  - `wlr_x11_backend_create()`: extension/version probing (`DRI3`, `SHM`, `Present`, `Xfixes`, `XInput`), atom setup, visual/depth selection, format/modifier discovery, transparent cursor creation.
  - `query_dri3_drm_fd()`: obtains DRM FD via DRI3 and prefers render node.
  - `query_formats()`: builds shm/dmabuf format sets and modifiers.
- **Dependencies**: XCB core + `dri3/present/render/shm/xfixes/xinput`, DRM (`xf86drm`), Wayland server loop/signals, wlroots backend/output/input/format-set APIs.
- **Integration role**: Acts as the backend entrypoint used by wlroots runtime; creates keyboard device, creates outputs on start, routes events to `output.c` and `input_device.c`, and exposes backend buffer capabilities (`WLR_BUFFER_CAP_DMABUF/SHM`).
- **Risks**:
  - SHM version check uses `major >= 1 || minor >= 2`; this is a loose comparison for “1.2+” and may admit unexpected version tuples.
  - Hard requirement on 24-bit depth/TrueColor visual can fail on unusual X servers.
  - If DRI3 FD query fails, backend degrades to no DMA-BUF (functional but lower capability).
- **Study notes**:
  - Event flow: `wl_event_loop_add_fd` → `x11_event` → `handle_x11_event`.
  - Cleanup order is important: outputs/input/devices/event source/format sets/XCB disconnect.

### `sources/graphics/wlroots/backend/x11/input_device.c`
- **Purpose**: Translates XInput2 events into wlroots keyboard/pointer/touch events.
- **Important symbols/config**:
  - `handle_x11_xinput_event()`: central dispatcher for key/button/motion/touch begin/update/end.
  - `x11_keyboard_impl`, `x11_pointer_impl`, `x11_touch_impl`: backend identity markers.
  - `update_x11_pointer_position()`: sync pointer position from `xcb_query_pointer`.
  - `wlr_input_device_is_x11()`: type/impl-based backend check.
- **Dependencies**: XInput2 event structs/opcodes, Linux input button codes, wlroots keyboard/pointer/touch interfaces and signals.
- **Integration role**: Per-output pointer/touch devices are created in `output.c`; this file feeds them runtime events and updates `x11->time`.
- **Risks**:
  - Scroll handling only maps wheel buttons 4/5 (vertical); no horizontal wheel mapping.
  - Keycode conversion uses `ev->detail - 8` (X11 convention); correctness depends on that offset assumption.
  - Touchpoint ID allocation is simple incremental-from-recent strategy, not a global allocator.
- **Study notes**:
  - Pointer/touch coordinates are normalized to output size before emitting.
  - Keyboard repeats flagged by XInput are dropped (`KEY_REPEAT`).

### `sources/graphics/wlroots/backend/x11/meson.build`
- **Purpose**: Build-system gate for X11 backend sources and dependencies.
- **Important symbols/config**:
  - `x11_required`: required pkg-config deps (`xcb-*` set).
  - Conditional `required: 'x11' in backends`; emits install/disable guidance.
  - Adds `backend.c`, `input_device.c`, `output.c`; sets `features += { 'x11-backend': true }`.
- **Dependencies**: Meson dependency resolution for XCB family libraries.
- **Integration role**: Ensures X11 backend compiles only when all required libs are present (or backend disabled).
- **Risks**:
  - Any missing XCB sub-dependency stops this backend subdir (`subdir_done()`), so feature presence is all-or-nothing.
- **Study notes**:
  - Clear separation of compile-time optional backend selection vs runtime backend creation.

### `sources/graphics/wlroots/backend/x11/output.c`
- **Purpose**: Implements wlroots output for X11 windows, including mode/commit/present path, buffer import (DMA-BUF/SHM), cursor upload, and Present event handling.
- **Important symbols/config**:
  - `SUPPORTED_OUTPUT_STATE`: accepted state bits.
  - `output_impl`: `.destroy/.test/.commit/.set_cursor/.move_cursor/.get_primary_formats`.
  - `wlr_x11_output_create()`: creates X11 window, selects XInput + Present events, sets WM properties and variable-refresh property, instantiates pointer/touch devices.
  - Buffer path: `output_commit_buffer()` + `create_x11_buffer()` + `import_dmabuf()` / `import_shm()`.
  - Present feedback: `handle_x11_present_event()` sends `wlr_output_send_present()` and `wlr_output_send_frame()`.
- **Dependencies**: XCB window/present/dri3/shm/render/xinput APIs, wlroots output state/present/buffer/renderer interfaces, pixel-format helpers.
- **Integration role**: Connects compositor output commits to X11 Present; tracks busy buffers via idle notifications; reports presentation timing/flags back to wlroots core.
- **Risks**:
  - Strict format/depth matching: non-matching DRM format or unsupported SHM stride is rejected.
  - `output_move_cursor()` is a stub (`TODO`, always true), so active pointer warping is effectively unsupported.
  - DRI3 < 1.2 path only supports single-plane implicit-modifier DMA-BUF import.
- **Study notes**:
  - Damage is merged with expose region and converted into XFixes region for Present.
  - `commit_seq` is used as Present serial, linking commit-to-present feedback.

