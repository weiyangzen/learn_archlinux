# Research: sources/virtualization-containers/qemu/ui/cursor_left_ptr.xpm

Source group: `group-037005-d1d4771cb8a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/ui/clipboard.c`
- **Purpose**: Core clipboard broker for QEMU UI peers. Tracks per-selection ownership/data, serial ordering, and notify/request flow.
- **Important symbols/config**: `clipboard_notifiers`, `cbinfo[]`, `cb_reset_serial_on_resume`, `qemu_clipboard_update()`, `qemu_clipboard_request()`, VM migration state (`vmstate_cbcontent`, `vmstate_cbinfo`).
- **Dependencies**: runstate hooks (`qemu_add_vm_change_state_handler`), notifier API, tracepoints, `ui/clipboard.h` structures.
- **Integration role**: Central layer used by frontends (Cocoa/DBus/etc.) to publish clipboard offers and lazily fetch payloads.
- **Risks**: Manual refcounting and mutable globals; owner must provide `request` callback when advertising available-but-not-buffered data (asserts enforce this); serial logic differs for client/server (`>=` vs `>`), so stale update handling is subtle.
- **Study notes**: Follow lifecycle: peer register → update info → lazy request → set data → notifier broadcast; also check suspended/resume serial reset behavior.

## `sources/virtualization-containers/qemu/ui/cocoa.m`
- **Purpose**: macOS Cocoa display backend (windowing, input, menus, clipboard bridge, console switching).
- **Important symbols/config**: `QemuCocoaView`, `QemuCocoaAppController`, `dcl_ops`, `with_bql()/bool_with_bql()`, keymap `mac_to_qkeycode_map`, options in `cocoa_display_init` (`full_screen`, `full_grab`, `show_cursor`, `swap_opt_cmd`, `left_command_key`, `zoom_to_fit`, `zoom_interpolation`).
- **Dependencies**: Cocoa/Quartz/Carbon APIs, QEMU display/input/console/clipboard/qmp APIs, runstate/system shutdown paths.
- **Integration role**: Registers as `DISPLAY_TYPE_COCOA`; drives rendering callbacks, sends keyboard/mouse to QEMU input, exposes machine/view/speed/device menus, syncs NSPasteboard with QEMU clipboard peer.
- **Risks**: Cross-thread coordination (main thread vs BQL thread) is complex; global state (`cbinfo`, `cbchangecount`, `allow_events`) can desync; blocking clipboard wait loop depends on event signaling and ownership checks.
- **Study notes**: Trace `cocoa_display_init()` end-to-end, then inspect `handleEventLocked()` modifier logic and clipboard path (`cocoa_refresh` + pasteboard owner callback).

## `sources/virtualization-containers/qemu/ui/console-gl.c`
- **Purpose**: OpenGL helper utilities for console surfaces (format mapping, texture create/update/render/destroy, viewport fit).
- **Important symbols/config**: `map_format()`, `surface_gl_create_texture()`, `surface_gl_create_texture_from_fd()` (`GL_EXT_memory_object*`), `surface_gl_setup_viewport()`.
- **Dependencies**: epoxy GL loader, pixman formats, shader blit helper (`qemu_gl_run_texture_blit`).
- **Integration role**: Backend-agnostic GL path used by display frontends/contexts that render `DisplaySurface`.
- **Risks**: Format support is narrow; extension-dependent FD import path may fail at runtime; OpenGL state assumptions (texture target, pixel store) must match caller expectations.
- **Study notes**: Compare desktop GL vs GLES path differences (`internalFormat` and alpha swizzle).

## `sources/virtualization-containers/qemu/ui/console-priv.h`
- **Purpose**: Internal console struct definition shared by UI implementation files.
- **Important symbols/config**: `struct QemuConsole` fields (`surface`, `scanout`, `gl`, `gl_block`, `ui_info`, timers, hw ops, coroutine queue).
- **Dependencies**: `ui/console.h`, coroutine/timer subsystems.
- **Integration role**: Private contract behind public console API; lets implementation files coordinate rendering, GL scanout, and async update flow.
- **Risks**: Internal ABI coupling across multiple `.c` files.
- **Study notes**: Read alongside `console.c` for field ownership/lifetime semantics.

## `sources/virtualization-containers/qemu/ui/console-vc-stubs.c`
- **Purpose**: No-op stubs for VC/text-console functions when full VC implementation is not built.
- **Important symbols/config**: Empty definitions for `qemu_text_console_update_size`, `vt100_update_cursor`, `qemu_text_console_handle_keysym`, `qemu_console_early_init`.
- **Dependencies**: same headers as VC path, but behavior intentionally inert.
- **Integration role**: Keeps link/API surface stable across build configurations.
- **Risks**: Features silently absent if build chooses stubs.
- **Study notes**: Compare with `console-vc.c` to understand what functionality disappears.

## `sources/virtualization-containers/qemu/ui/console-vc.c`
- **Purpose**: Real VC backend: VT100 text console + VC chardev implementation.
- **Important symbols/config**: `QemuTextConsole`/`QemuFixedTextConsole`, `VCChardev`, `vc_chr_open/parse/write`, `vt100_*` integration, size/encoding options (`width/height/cols/rows/encoding`).
- **Dependencies**: chardev core, QOM type system, vt100 engine, display surface/text update API, key/value options parser.
- **Integration role**: Provides interactive text consoles (`vc`) and pipes guest textual I/O through VT100 rendering and chardev frontend/backend.
- **Risks**: Output FIFO/backpressure correctness; differing behavior fixed vs resizable text console; encoding mismatch can corrupt glyph output.
- **Study notes**: Start at `vc_chr_open()`; it defines object type selection, surface creation, VT init callbacks, and banner output.

## `sources/virtualization-containers/qemu/ui/console.c`
- **Purpose**: Core console framework for all display backends (registration, listeners, refresh loop, scanout modes, GL paths, cursor/mouse propagation).
- **Important symbols/config**: `DisplayState`, global `consoles`, `qemu_console_register_listener()`, `qemu_console_set_surface()`, `qemu_console_gl_scanout_*`, `qemu_display_*` backend registration/selection, UI info debounce timer.
- **Dependencies**: QOM/object model, timers/main loop, module loader, input/display APIs, dmabuf/GL abstractions, chardev/text console helpers.
- **Integration role**: Central dispatch layer between guest display producers and host UI consumers.
- **Risks**: Many mutable global lists/queues; console ordering/index renumbering logic is phase-sensitive; GL block/unblock imbalance can stall pipeline.
- **Study notes**: Build mental model by following one listener lifecycle and one scanout transition (`SURFACE` ↔ `TEXTURE`/`DMABUF`).

## `sources/virtualization-containers/qemu/ui/cp437.c`
- **Purpose**: Unicode→CP437 conversion for VGA-font rendering compatibility.
- **Important symbols/config**: sparse page tables `uni2cp437_pageXX`, dispatch table `uni2cp437_page[]`, `unicode_to_cp437()`.
- **Dependencies**: none beyond stdint and local header.
- **Integration role**: Character fallback path for text UI components expecting CP437 glyph indices.
- **Risks**: Unmapped characters collapse to `'?'`; only BMP (`<=0xffff`) supported.
- **Study notes**: Validate expected mappings for line-drawing and symbol-heavy VT output.

## `sources/virtualization-containers/qemu/ui/cp437.h`
- **Purpose**: Public declaration for CP437 conversion helper.
- **Important symbols/config**: `int unicode_to_cp437(uint32_t codepoint);`
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Small interface consumed by text rendering code.
- **Risks**: None significant; behavior defined in `.c`.
- **Study notes**: Treat as narrow utility API.

## `sources/virtualization-containers/qemu/ui/curses.c`
- **Purpose**: curses/ncurses display backend supporting both text and graphic console interaction in terminal.
- **Important symbols/config**: `dcl_ops`, `curses_refresh()`, `font_setup()` (`iconv` conversions), `curses_calc_pad()` centering/scaling behavior, SIGWINCH handling, optional `keyboard_layout`.
- **Dependencies**: curses wide-char APIs, iconv, terminal ioctls/signals, QEMU input/console APIs.
- **Integration role**: Registers `DISPLAY_TYPE_CURSES`; polls terminal keys, maps to scancodes/keysyms, renders console buffer with color/glyph conversion.
- **Risks**: Locale/charset conversion fragility; terminal capability variance; key ambiguity (ESC/Alt handling and collisions) can misroute input.
- **Study notes**: Focus on key path (`console_getch` → conversion tables → graphic/text injection) and glyph path (`font_setup` + `vga_to_curses`).

## `sources/virtualization-containers/qemu/ui/curses_keys.h`
- **Purpose**: Static translation tables/macros from curses key events to scancodes/keysyms/QEMU key constants.
- **Important symbols/config**: modifier bit macros (`SHIFT/CNTRL/ALT/ALTGR`), `_curses2keycode`, `_curseskey2keycode`, `_curses2qemu`, `_curseskey2qemu`, `name2keysym`.
- **Dependencies**: `<curses.h>`, keymap definitions.
- **Integration role**: Data-driven keyboard mapping used by `curses.c`.
- **Risks**: Table incompleteness/collisions are expected and require fallback logic.
- **Study notes**: Verify reserved console-switch shortcut (`Alt+1..9`) behavior against comments.

## `sources/virtualization-containers/qemu/ui/cursor.c`
- **Purpose**: Cursor object creation/refcounting and monochrome/pixel conversion helpers, including built-in XPM cursors.
- **Important symbols/config**: `cursor_parse_xpm()`, `cursor_alloc/ref/unref`, `cursor_set_mono()`, `cursor_get_mono_mask()`, built-ins `cursor_builtin_hidden/left_ptr`.
- **Dependencies**: console cursor type definitions, included XPM assets.
- **Integration role**: Supplies frontend-agnostic cursor bitmaps and conversion routines for guest pointer shapes.
- **Risks**: XPM parse is strict; size capped at 512x512; parsing loop uses `x < height` in pixel pass (looks like a width/height bug for non-square XPM).
- **Study notes**: Audit monochrome XOR/AND algorithm comments vs implementation for Windows pointer semantics.

## `sources/virtualization-containers/qemu/ui/cursor_hidden.xpm`
- **Purpose**: Built-in fully transparent 32x32 cursor asset.
- **Important symbols/config**: one color (`None`), blank pixel grid.
- **Dependencies**: consumed by `cursor_builtin_hidden()`.
- **Integration role**: used when UI wants to hide pointer via cursor image.
- **Risks**: none.
- **Study notes**: Useful sanity fixture for XPM parser.

## `sources/virtualization-containers/qemu/ui/cursor_left_ptr.xpm`
- **Purpose**: Built-in classic left-pointer 32x32 cursor asset.
- **Important symbols/config**: 3-color palette (`black`, `white`, `None`).
- **Dependencies**: consumed by `cursor_builtin_left_ptr()`.
- **Integration role**: default visible cursor sprite.
- **Risks**: none direct; coupled to XPM parser correctness.
- **Study notes**: Good sample to validate alpha/color decoding path.

## `sources/virtualization-containers/qemu/ui/dbus-chardev.c`
- **Purpose**: DBus-facing chardev type layered on socket chardev, exporting chardev control over QEMU Display1 DBus API.
- **Important symbols/config**: `TYPE_CHARDEV_DBUS`, `dbus_chr_register()` (fd handoff), `dbus_chr_open()` (delegates to socket backend with `server=on,wait=off`), export/unexport object lifecycle hooks.
- **Dependencies**: GDBus/GObject, optional Unix FD passing, chardev core, DBus display event notifier.
- **Integration role**: Bridges chardev endpoints into DBus object manager so external clients can attach and control streams.
- **Risks**: Caller/FD validation and ownership are critical; finalize/open notifications must remain balanced.
- **Study notes**: Follow object path generation and event-driven export state (`DBUS_DISPLAY_CHARDEV_OPEN/CLOSE`).

## `sources/virtualization-containers/qemu/ui/dbus-clipboard.c`
- **Purpose**: DBus clipboard bridge for QEMU display service, mapping QEMU clipboard peer model to DBus `register/grab/release/request`.
- **Important symbols/config**: MIME fixed to `text/plain;charset=utf-8`, `DBusClipboardRequest` timeout (5s), `dbus_clipboard_register/unregister`, `dbus_clipboard_qemu_request()`, `dbus_clipboard_notify()`.
- **Dependencies**: GDBus sync/async calls, core clipboard API (`qemu_clipboard_*`), QEMU main loop timeout.
- **Integration role**: Enables remote DBus peer to own clipboard selection and request payloads while respecting serial ordering.
- **Risks**: Single registered peer model; synchronous DBus request in `qemu_request` path can block; pending request cancellation/timeout handling must avoid leaks.
- **Study notes**: Inspect serial semantics (`qemu_clipboard_check_serial(info, true)`) and owner checks to understand stale update rejection.

## `sources/virtualization-containers/qemu/ui/dbus-console.c`
- **Purpose**: Exposes each QEMU console over DBus with console metadata plus keyboard/mouse/touch control interfaces and listener registration.
- **Important symbols/config**: `DBusDisplayConsole` object, `dbus_console_dcl_ops`, methods for keyboard press/release, mouse abs/rel/button, multitouch send, `set_uiinfo`, listener socket registration.
- **Dependencies**: GDBus/GObject, input subsystem (`qkbd_state`, `qemu_input_*`), console APIs, optional Unix FD passing.
- **Integration role**: Remote-control/control-plane frontend for display and input via DBus Display1.
- **Risks**: `touch_slots` is static global (shared across consoles); method validation differs by current mouse mode (absolute vs relative), so client state drift can cause errors.
- **Study notes**: Read `dbus_display_console_new()` first; it wires all interfaces, notifier hooks, and listener registration in one place.

