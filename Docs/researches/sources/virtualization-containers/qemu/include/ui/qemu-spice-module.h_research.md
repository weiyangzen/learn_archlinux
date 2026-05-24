# Research: sources/virtualization-containers/qemu/include/ui/qemu-spice-module.h

Source group: `group-036465-48aa37f5d3e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/ui/clipboard.h`
- **Purpose:** Declares QEMU’s internal clipboard abstraction for UI frontends, remote protocols, and guest-agent bridges.
- **Important symbols/config:** `QemuClipboardPeer`, `QemuClipboardInfo` (refcounted, per-selection data), `QemuClipboardContent`, enums for type/selection/notify, `vmstate_cbinfo` for migration state.
- **Dependencies:** `qemu/notify.h` (peer notifications), `migration/vmstate.h` (state migration), GLib autoptr cleanup macro.
- **Integration role:** Central broker API (`register/unregister`, `update`, `request`, `set_data`, ownership/serial checks) used by GTK/VNC/SPICE/vdagent paths.
- **Risks:** Ownership/serial ordering bugs can cause stale clipboard races; lazy data fetch (`request`) can deadlock if callbacks misbehave; only text type currently supported despite extensible shape.
- **Study notes:** Track where `qemu_clipboard_check_serial()` and `qemu_clipboard_reset_serial()` are used to understand multi-client conflict resolution.

### `sources/virtualization-containers/qemu/include/ui/console.h`
- **Purpose:** Core display/input console API and object model (`QemuConsole`) for text + graphics backends.
- **Important symbols/config:** Console object types, input constants, `DisplayChangeListenerOps`, `GraphicHwOps`, `DisplayGLCtxOps`, scanout enums (`SURFACE/TEXTURE/DMABUF`), UI metadata (`QemuUIInfo`), cursor API.
- **Dependencies:** QOM (`qom/object.h`), pixman types, input/surface/dmabuf headers, QAPI UI types.
- **Integration role:** Hub between emulated display devices and UI backends (GTK/SDL/VNC/SPICE); exposes listener registration, updates, GL context handling, console lookup, and display plugin registration.
- **Risks:** Large callback surface with many optional/required combinations; GL/DMABUF capability mismatch can cause runtime failures; async `gfx_update` contract requires strict completion via `qemu_console_hw_update_done()`.
- **Study notes:** Map each backend’s `DisplayChangeListenerOps` implementation against required GL callbacks to spot unsupported paths.

### `sources/virtualization-containers/qemu/include/ui/dbus-display.h`
- **Purpose:** Small guard helper to validate D-Bus display activation.
- **Important symbols/config:** `qemu_using_dbus_display(Error **errp)` inline check.
- **Dependencies:** `qapi/error.h`, `ui/dbus-module.h` (`using_dbus_display` global).
- **Integration role:** Standardized precondition check for monitor/QMP commands touching D-Bus display.
- **Risks:** Global-state reliance; callers must propagate `errp` correctly.
- **Study notes:** Find all call sites to see whether errors are user-facing or internal only.

### `sources/virtualization-containers/qemu/include/ui/dbus-module.h`
- **Purpose:** Declares pluggable D-Bus display ops and activation flag.
- **Important symbols/config:** `QemuDBusDisplayOps.add_client`, globals `using_dbus_display`, `qemu_dbus_display`.
- **Dependencies:** `Error` type via transitive includes in users.
- **Integration role:** Module boundary allowing optional D-Bus display implementation to be linked/initialized separately.
- **Risks:** Function pointer table must be initialized before use; weak compile-time guarantees.
- **Study notes:** Trace initialization order for `qemu_dbus_display` assignment.

### `sources/virtualization-containers/qemu/include/ui/dmabuf.h`
- **Purpose:** API for `QemuDmaBuf` lifecycle and metadata/fence handling.
- **Important symbols/config:** `DMABUF_MAX_PLANES`, constructor args (geometry, format, modifier, FDs, fences, orientation), getter/setter suite.
- **Dependencies:** DMABUF-capable display backends and GL helpers; GLib autoptr cleanup.
- **Integration role:** Shared transport object for zero-copy scanout between device renderers and UI consumers (EGL/SDL/GTK/SPICE).
- **Risks:** FD ownership/dup/close semantics are easy to misuse; fence FD/sync object lifecycle bugs can cause GPU stalls or leaks.
- **Study notes:** Verify which side calls `qemu_dmabuf_close()` vs `qemu_dmabuf_free()` in each backend.

### `sources/virtualization-containers/qemu/include/ui/egl-context.h`
- **Purpose:** EGL-specific wrappers for `DisplayGLCtx` context creation/current/destroy.
- **Important symbols/config:** `qemu_egl_create_context`, `qemu_egl_destroy_context`, `qemu_egl_make_context_current`.
- **Dependencies:** `ui/console.h` GL context abstraction, `ui/egl-helpers.h`, `EGLContext`.
- **Integration role:** Backend-agnostic console GL layer delegates concrete EGL context ops here.
- **Risks:** Context sharing/current-thread handling errors are typically backend/runtime specific.
- **Study notes:** Compare with SDL/GTK GL context ops for consistency.

### `sources/virtualization-containers/qemu/include/ui/egl-helpers.h`
- **Purpose:** Shared EGL utility layer for framebuffer, texture blit/blend, display/context init, and DMABUF import/export.
- **Important symbols/config:** Globals (`qemu_egl_display`, `qemu_egl_config`, mode flags), `egl_fb` struct/utilities, `qemu_egl_has_dmabuf`, GBM-gated DMABUF helpers.
- **Dependencies:** Epoxy GL/EGL, optional GBM/X11/Win32, `ui/shader.h`, `ui/console.h`.
- **Integration role:** Common low-level rendering + buffer interop used by GTK/SDL/SPICE GL paths.
- **Risks:** Heavy `#ifdef` matrix; platform-specific init paths can drift; global EGL state can complicate multi-display/threaded scenarios.
- **Study notes:** Build a platform table (X11/GBM/Win32) of which init functions are compiled and used.

### `sources/virtualization-containers/qemu/include/ui/gtk.h`
- **Purpose:** Public/internal GTK frontend structures and function declarations.
- **Important symbols/config:** `GtkDisplayState`, `VirtualConsole` union (`gfx`/`vte`), clipboard integration (`QemuClipboardPeer` fields), optional OpenGL and VTE fields.
- **Dependencies:** GTK/GDK/X11/Wayland headers, clipboard/console/input keyboard state, optional EGL helpers.
- **Integration role:** Concrete desktop UI implementation wiring QEMU console events to GTK widgets, scaling, menus, clipboard, GL scanout.
- **Risks:** Very stateful struct with many ownership edges (widgets, surfaces, GL resources); compile-time feature branches increase test surface.
- **Study notes:** Follow lifecycle entry points (`gd_*_init`, window create/destroy, clipboard init) to map resource ownership.

### `sources/virtualization-containers/qemu/include/ui/input.h`
- **Purpose:** Unified input routing, event queueing, and keycode mapping API.
- **Important symbols/config:** `QemuInputHandler` + register/activate/bind API, event send/sync functions, absolute/relative/multitouch queue helpers, mapping tables for many host keycode sets.
- **Dependencies:** QAPI UI event types, `Notifier`, `QemuConsole`, `DeviceState`.
- **Integration role:** Converts host/frontend events to guest-targeted QEMU input events across backends and devices.
- **Risks:** Mode mismatches (absolute vs relative), incorrect mapping tables, and missing sync points can cause stuck/misinterpreted input.
- **Study notes:** Inspect `qemu_input_check_mode_change()` and notifier usage to understand pointer grab transitions.

### `sources/virtualization-containers/qemu/include/ui/kbd-state.h`
- **Purpose:** Keyboard state tracker to avoid invalid/stuck key sequences.
- **Important symbols/config:** `QKbdState`, modifier enum, key event processing, delay injection, full key lift, console switch support.
- **Dependencies:** QAPI keycodes, input send path via console.
- **Integration role:** Frontends (GTK/SDL/etc.) use it as a safety layer before dispatching guest key events.
- **Risks:** If state isn’t reset on focus/console changes, guest can see stuck modifiers; delay settings can affect automation timing.
- **Study notes:** Prioritize call sites of `qkbd_state_switch_console()` and `qkbd_state_lift_all_keys()`.

### `sources/virtualization-containers/qemu/include/ui/pixel_ops.h`
- **Purpose:** Inline RGB-to-packed-pixel conversion helpers for common bit depths/layouts.
- **Important symbols/config:** `rgb_to_pixel8/15/16/24/32` plus BGR variants.
- **Dependencies:** None beyond C integer operations.
- **Integration role:** Utility math likely used in software rendering or legacy display paths.
- **Risks:** No alpha handling; assumes input channel width and truncation behavior; easy endianness/layout confusion if misapplied.
- **Study notes:** Cross-check callers against target pixel format definitions in `qemu-pixman.h`.

### `sources/virtualization-containers/qemu/include/ui/pixman-minimal.h`
- **Purpose:** Minimal in-tree pixman-compatible subset used when external pixman is unavailable.
- **Important symbols/config:** Format macros/enums, `pixman_image` struct, refcount and destroy callbacks, overflow-safe `create_bits()`, image accessors.
- **Dependencies:** GLib allocators, overflow builtins, utility macros (`DIV_ROUND_UP`, `unlikely`).
- **Integration role:** Compatibility fallback keeping UI/surface code buildable without `CONFIG_PIXMAN`.
- **Risks:** API subset may diverge from full pixman behavior/perf; direct struct layout assumptions can break if mixed with full pixman expectations.
- **Study notes:** Compare conditional paths in `qemu-pixman.h` to identify functionality unavailable in minimal mode.

### `sources/virtualization-containers/qemu/include/ui/qemu-pixman.h`
- **Purpose:** QEMU wrapper around pixman formats, conversions, and helper image utilities.
- **Important symbols/config:** Endianness-stable `PIXMAN_BE_*`/`PIXMAN_LE_*` aliases, `PixelFormat` struct, DRM<->pixman converters, shareable image API, optional pixman-only helper functions.
- **Dependencies:** external or minimal pixman, QAPI errors, platform handle types (Win32 vs POSIX).
- **Integration role:** Canonical format translation layer used by surfaces, screenshot/encode paths, and display backends.
- **Risks:** Format/endian mismatch bugs are subtle and backend-specific; shared-handle APIs require OS-specific correctness.
- **Study notes:** Audit `qemu_default_pixman_format()` consumers for assumptions about host endianness.

### `sources/virtualization-containers/qemu/include/ui/qemu-spice-module.h`
- **Purpose:** Declares dynamic SPICE operation table and `using_spice` state.
- **Important symbols/config:** `QemuSpiceOps` callbacks for init/display/password/migration/client attach; extra hooks under `CONFIG_SPICE`.
- **Dependencies:** optional `<spice.h>`, `Error`, time types.
- **Integration role:** Indirection boundary between core QEMU and SPICE module implementation.
- **Risks:** Null/partial ops table initialization can fail late at runtime.
- **Study notes:** Check where `qemu_spice` is populated and whether stubs exist when SPICE is disabled.

### `sources/virtualization-containers/qemu/include/ui/qemu-spice.h`
- **Purpose:** SPICE-facing public API plus runtime “is SPICE active” guard.
- **Important symbols/config:** Display/input init helpers, interface attach/query, migration info, inline `qemu_using_spice()`.
- **Dependencies:** `qemu-spice-module.h`, `qapi/error.h`, optional `spice.h`.
- **Integration role:** Primary include for code that optionally interacts with SPICE at runtime and compile time.
- **Risks:** Dual compile/runtime gating (`CONFIG_SPICE` + `using_spice`) can produce confusing behavior if callers check only one.
- **Study notes:** Separate “compiled with SPICE” from “SPICE currently enabled” in downstream logic.

### `sources/virtualization-containers/qemu/include/ui/rect.h`
- **Purpose:** Tiny rectangle utility type and inline geometry helpers.
- **Important symbols/config:** `QemuRect`, init/translate/intersect.
- **Dependencies:** math macros `MAX/MIN`, fixed-width integer types.
- **Integration role:** Common geometry primitive for UI update regions/cursor or clipping logic.
- **Risks:** 16-bit coordinate/size fields can overflow in extreme virtual resolutions.
- **Study notes:** Check whether callers sanitize dimensions before casting to `int16_t`/`uint16_t`.

### `sources/virtualization-containers/qemu/include/ui/sdl2.h`
- **Purpose:** Internal declarations for SDL2 frontend state and rendering/input functions.
- **Important symbols/config:** `sdl2_console` state (window/renderer/GL/kbd/dmabuf), 2D and GL listener callbacks, scanout APIs, key processing.
- **Dependencies:** SDL2 (+ optional SDL_image), keyboard state tracker, optional EGL helpers.
- **Integration role:** Alternate desktop frontend parallel to GTK, implementing `DisplayChangeListener` and input bridge.
- **Risks:** Mix of SDL renderer + GL paths increases state complexity; hotkey/grab/modifier handling can desync without strict state resets.
- **Study notes:** Review transitions between `sdl2_2d_*` and `sdl2_gl_*` paths and when `has_dmabuf` is set.

### `sources/virtualization-containers/qemu/include/ui/shader.h`
- **Purpose:** Minimal abstraction for QEMU GL shader lifecycle and texture blit draw call.
- **Important symbols/config:** opaque `QemuGLShader`, `qemu_gl_init_shader`, `qemu_gl_fini_shader`, `qemu_gl_run_texture_blit`.
- **Dependencies:** GL-capable backends.
- **Integration role:** Shared primitive used by EGL/GL backends for textured output compositing.
- **Risks:** Opaque API hides state assumptions; lifecycle ordering must match GL context ownership.
- **Study notes:** Inspect implementation to see if shader objects are per-context or shared.

### `sources/virtualization-containers/qemu/include/ui/spice-display.h`
- **Purpose:** SPICE display bridge definitions, including software and optional GL scanout data paths.
- **Important symbols/config:** `SimpleSpiceDisplay`, update/cursor structs, memslot constants, async I/O mode enum, cookie types, GL-only fields under `HAVE_SPICE_GL`.
- **Dependencies:** SPICE protocol headers, QEMU threading/timers/BH, pixman, console, optional EGL helpers.
- **Integration role:** Connects QEMU display updates/cursor events and QXL device interactions to SPICE server transport.
- **Risks:** Cross-thread shared state guarded by mutex is high-risk for races; many conditional GL fields and async modes complicate correctness.
- **Study notes:** Focus on lock boundaries around `updates` queue and cursor fields; trace `qxl_async_io` usage to understand serialization guarantees.

### `sources/virtualization-containers/qemu/include/ui/surface.h`
- **Purpose:** `DisplaySurface` abstraction wrapping pixman image + optional GL/shareable metadata.
- **Important symbols/config:** constructors (`from`, `pixman`, placeholder, default), `QEMU_ALLOCATED_FLAG`/`QEMU_PLACEHOLDER_FLAG`, inline accessors for size/stride/data/format.
- **Dependencies:** `ui/qemu-pixman.h`, optional shader/GL texture field.
- **Integration role:** Fundamental framebuffer object exchanged between display hardware emulation and UI listeners.
- **Risks:** Ownership flags + external image backing can cause double-free/leaks if lifecycle contracts are violated.
- **Study notes:** Identify which constructors set allocation flags and who frees underlying pixman image.

### `sources/virtualization-containers/qemu/include/ui/win32-kbd-hook.h`
- **Purpose:** Win32-specific keyboard hook control surface.
- **Important symbols/config:** `win32_kbd_set_window(void *hwnd)`, `win32_kbd_set_grab(bool)`.
- **Dependencies:** Win32 backend implementation (not shown here).
- **Integration role:** Allows Windows frontend to route keyboard hook behavior based on active window and input grab state.
- **Risks:** `void *hwnd` weak typing can hide misuse; platform-specific behavior may diverge from cross-platform grab semantics.
- **Study notes:** Compare with SDL/GTK grab logic to understand consistency of host key capture behavior.

