# Research: sources/virtualization-containers/qemu/ui/win32-kbd-hook.c

Source group: `group-037010-208209364e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/ui/vnc.c`
- **Purpose**: Main QEMU VNC server implementation: listener setup, client lifecycle, RFB protocol state machine, auth negotiation, framebuffer dirty tracking/encoding, input handling, optional audio/clipboard/power-control extensions, and QMP query/event plumbing.
- **Important symbols/config**:  
  `vnc_displays` global registry; `vnc_connect()/vnc_disconnect_start()/vnc_disconnect_finish()`; `protocol_version()/protocol_client_auth()/protocol_client_msg()` state handlers; `set_encodings()` feature negotiation; `vnc_refresh()/vnc_refresh_server_surface()/vnc_update_client()` refresh pipeline; `vnc_display_open()` option parsing; auth constants via `vnc_display_setup_auth()`; throttling via `vnc_update_throttle_offset()` and hard cap in `vnc_write()`.
- **Dependencies**: QIO channels/listeners, QAPI event/query types, Pixman surfaces, QEMU console/input/kbd APIs, crypto (DES challenge, TLS creds/session, random), optional SASL, audio capture backend, worker-job subsystem (`vnc-jobs`), clipboard/XVP helpers.
- **Integration role**: Central orchestrator between VM display/input subsystems and remote VNC/WebSocket clients; exposes runtime management via QMP (`query-vnc`, `query-vnc-servers`, cert reload, address updates).
- **Risks**:  
  Complex async state transitions (read/write watches, disconnect while jobs run).  
  Security-sensitive auth surface (legacy DES VNC auth, multiple auth modes, websocket/TLS mapping).  
  Potential DoS/memory pressure from output buffering despite throttles (mitigated by limits).  
  High protocol complexity with many optional extensions and compile-time paths (`CONFIG_VNC_SASL`, `CONFIG_PNG`, `CONFIG_VNC_JPEG`).
- **Study notes**: Trace flow from `vnc_display_open()` -> `vnc_connect()` -> `vnc_start_protocol()` -> auth -> `protocol_client_msg()`; then inspect worker encoding files for rect/job execution details.

### `sources/virtualization-containers/qemu/ui/vnc.h`
- **Purpose**: Public/internal header defining VNC core types, protocol constants, feature bits, state structs, and cross-file function contracts.
- **Important symbols/config**:  
  Core structs: `VncDisplay`, `VncState`, `VncWorker`, `VncConnection`, `VncSurface`.  
  Dirty map geometry: `VNC_DIRTY_PIXELS_PER_BIT`, `VNC_MAX_WIDTH/HEIGHT`, `VNC_DIRTY_BPL`.  
  Protocol IDs: auth enums, encoding constants, client/server message IDs, QEMU extension message IDs.  
  Feature flags: `enum VncFeatures` with `vnc_has_feature()/vnc_set_feature()`.
- **Dependencies**: QEMU threading/queues/buffer/audio/clipboard/input types, QIO/TLS/socket types, zlib, pixman-related format assumptions (`VNC_SERVER_FB_FORMAT`).
- **Integration role**: Contract layer tying `vnc.c` with encoding modules (`hextile/zlib/tight/zrle`), auth modules, websocket/SASL code, and clipboard/XVP handlers.
- **Risks**: Fixed geometry limits can truncate very large displays; many compile-time feature gates change struct layout/behavior; tight coupling of protocol constants to implementation paths.
- **Study notes**: Use as map before reading encoding/auth companion files; verify any new extension updates both constants and parser/feature negotiation paths.

### `sources/virtualization-containers/qemu/ui/vnc_keysym.h`
- **Purpose**: Static `name2keysym` lookup table mapping symbolic key names to X11 keysym values used by keyboard layout translation.
- **Important symbols/config**: `name2keysym[]` terminated by `{NULL,0}`; covers ASCII, Latin extensions, modifiers, function keys, dead keys, and many locale-specific keysyms.
- **Dependencies**: `keymaps.h` type `name2keysym_t`; consumed by `kbd_layout_new(...)` in VNC setup.
- **Integration role**: Data source for converting user-specified keyboard layout names/symbols into scancode translation logic used by `key_event()`/`do_key_event()`.
- **Risks**: Static table maintenance burden; duplicates/alias entries can be confusing; missing symbols affect layout fidelity rather than fail-fast.
- **Study notes**: Treat as generated/reference-like mapping data; keyboard behavior debugging should focus on `keysym2scancode` pipeline plus this table’s coverage.

### `sources/virtualization-containers/qemu/ui/vt100.c`
- **Purpose**: VT100-like text console renderer and escape-sequence interpreter for QEMU chardev/virtual console UI.
- **Important symbols/config**:  
  Rendering helpers `vt100_putcharxy()`, `vt100_refresh()`, `vt100_set_image()`.  
  Scrollback/cursor logic `DEFAULT_BACKSCROLL`, `vt100_put_lf()`, `vt100_scroll()`, timer-driven blinking (`cursor_timer`).  
  Parser state machine in `vt100_putchar()` with states `NORM/ESC/CSI/G0/G1/OSC`; CSI handlers (`A/B/C/D/H/J/K/m/P/@/n/s/u`).  
  UTF-8 DFA decoder `bh_utf8_decode()` with CP437 conversion.
- **Dependencies**: Pixman drawing, VGA font glyphs, CP437 conversion, QEMU timer/fifo/console/chardev APIs, trace hooks.
- **Integration role**: Implements local terminal emulation path (not VNC protocol) used for text-console presentation and key I/O transformation.
- **Risks**: Partial VT100 coverage (not full terminal emulation); OSC handling intentionally swallows content; fixed-size FIFO for output may drop bursts; many in-place buffer/cell moves require careful bounds discipline.
- **Study notes**: Parser is readable and good starting point for adding missing CSI/OSC behavior; verify redraw invalidation math when changing scroll/cursor behavior.

### `sources/virtualization-containers/qemu/ui/vt100.h`
- **Purpose**: Interface and state definition for VT100 emulator component.
- **Important symbols/config**: `TextAttributes`, `TextCell`, `TTYState`, `QemuVT100` fields for geometry, scrollback, parser state, UTF-8 decoder state, update regions, callbacks, and output FIFO.
- **Dependencies**: chardev encoding enum, pixman image type via console headers, FIFO/QTAILQ primitives.
- **Integration role**: Shared contract between frontend console code and `vt100.c`; enables embedding with callback hooks (`image_update`, `out_flush`).
- **Risks**: Bitfield attributes and compact cell model limit richer text features; `MAX_ESC_PARAMS` is small (3), so some sequences are truncated.
- **Study notes**: Useful checklist for lifecycle: `vt100_init()` -> input/keysym/update -> `vt100_fini()`.

### `sources/virtualization-containers/qemu/ui/win32-kbd-hook.c`
- **Purpose**: Windows low-level keyboard hook to capture/forward key events to QEMU window during keyboard grab.
- **Important symbols/config**: `keyboard_hook_cb()` event filter; global hook/window/grab state (`win32_keyboard_hook`, `win32_window`, `win32_grab`); setup/teardown via `win32_kbd_set_window()`, notifier-based unhook at exit.
- **Dependencies**: Win32 APIs (`SetWindowsHookEx`, `SendMessage`, `GetFocus`, hook constants), QEMU exit notifier.
- **Integration role**: Platform-specific input bridge ensuring grabbed keyboard combinations are delivered to QEMU guest, including AltGr handling.
- **Risks**: Global mutable state, focus-sensitive behavior, and hook lifecycle correctness are critical; incorrect filtering can break modifier behavior or steal host shortcuts.
- **Study notes**: AltGr workaround (`VK_LCONTROL` with scanCode bit `0x200`) is key interoperability detail.

### `sources/virtualization-containers/qemu/ui/x_keymap.c`
- **Purpose**: Detect X11 keyboard mapping flavor and return corresponding QEMU scancode-to-qcode translation table.
- **Important symbols/config**: `qemu_xkeymap_mapping_table()`; heuristics via XKB keycode names and fallback keycode probes (`XK_Page_Up` values), plus platform checks (`check_for_xwin`, `check_for_xquartz`).
- **Dependencies**: X11/XKB APIs, QEMU input mapping tables (`qemu_input_map_*_to_qcode`), tracing/logging.
- **Integration role**: Chooses correct keymap table for X11 frontends so host key events map predictably into guest keycodes.
- **Risks**: Heuristic detection can fail on uncommon servers/layout stacks; unknown mapping returns `NULL` and relies on warning/reporting.
- **Study notes**: If keyboard mismaps occur on new environments, extend detection heuristics or add new mapping table path.

### `sources/virtualization-containers/qemu/ui/x_keymap.h`
- **Purpose**: Minimal header exposing X11 keymap table selection API.
- **Important symbols/config**: `qemu_xkeymap_mapping_table(Display *dpy, size_t *maplen)`.
- **Dependencies**: Xlib `Display`, GLib/QEMU integer types via inclusion chain.
- **Integration role**: Frontend-facing declaration consumed by X11 UI/input code.
- **Risks**: Tiny API surface; main risk is callers not handling `NULL` map result.
- **Study notes**: Pair with `x_keymap.c` warnings path when auditing keyboard initialization robustness.

