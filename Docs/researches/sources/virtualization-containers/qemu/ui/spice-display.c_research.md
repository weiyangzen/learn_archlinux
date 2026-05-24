# Research: sources/virtualization-containers/qemu/ui/spice-display.c

Source group: `group-037007-2b3655f34495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/ui/input-barrier.c`
- **Purpose:** Implements QOM object `input-barrier` that connects QEMU to a Barrier/Synergy-style server and translates remote keyboard/mouse protocol messages into QEMU input events.
- **Key symbols/config:** `InputBarrier` state (socket, display geometry, name/server/port properties), protocol parser/serializer (`readcmd`, `writecmd`), key/button mapping helpers, default server `localhost:24800`, default display area `1920x1080`.
- **Dependencies:** QIO socket channels, main loop watches, QOM/UserCreatable, `ui/input.h`, keymap conversion (`keymaps.h`, `name2keysym` from VNC symbols).
- **Integration role:** Registers type via `type_init`; can be created from QEMU object properties; forwards protocol input to `qemu_input_queue_*` / `qemu_input_event_send_key_qcode`.
- **Risks:** No SSL and option handling marked TODO; uses fixed buffer and direct casts in read/write macros; malformed/partial protocol input causes disconnect; unknown commands map to error or connection removal.
- **Study notes:** Focus on handshake (`Hello`/`HelloBack`) + `QInfo`/`DInfo`, and how X11 key IDs become QCodes through `kbd_layout` or static lookup maps.

### `sources/virtualization-containers/qemu/ui/input-barrier.h`
- **Purpose:** Defines Barrier protocol constants, command enums, message structs, and union payload for parser/encoder.
- **Key symbols/config:** `BARRIER_VERSION_MAJOR/MINOR` = `1.6`, `enum barrierCmd`, `BARRIER_MAX_OPTIONS`, `struct barrierMsg`.
- **Dependencies:** Consumed primarily by `input-barrier.c`.
- **Integration role:** Shared protocol contract for command IDs and payload layout.
- **Risks:** Tight coupling to protocol layout; extending enums/structs requires synchronized parser updates.

### `sources/virtualization-containers/qemu/ui/input-keymap.c`
- **Purpose:** Central conversion helpers between Linux/USB/X11/etc. keycodes and QEMU QCode/scancode spaces.
- **Key symbols/config:** Map arrays included from generated `.c.inc`; conversion APIs like `qemu_input_linux_to_qcode`, `qemu_input_key_number_to_qcode`, `qemu_input_key_value_to_scancode`.
- **Dependencies:** Generated keymap include files, `ui/input.h`, `keymaps.h`, Linux input headers.
- **Integration role:** Used by multiple input frontends (SDL, evdev, Spice, Barrier, QMP key injection path).
- **Risks:** Returns `0` for out-of-range/unmapped values, so callers must tolerate invalid/no-op mappings.
- **Study notes:** Pause key special-case scancode sequence is handled here.

### `sources/virtualization-containers/qemu/ui/input-legacy.c`
- **Purpose:** Compatibility bridge from legacy mouse/keyboard/LED callback APIs to the newer input core.
- **Key symbols/config:** `QEMUPutMouseEntry`, `QEMUPutKbdEntry`, LED handler queue; `qmp_send_key`; register/activate/remove mouse handlers.
- **Dependencies:** `ui/input.h`, QAPI UI commands, `ui/console.h`.
- **Integration role:** Lets older devices and monitor commands keep working while internally using modern event routing.
- **Risks:** Mixed old/new pathways can hide ordering assumptions; wheel events are translated into synthetic button pulses.

### `sources/virtualization-containers/qemu/ui/input-linux.c`
- **Purpose:** `input-linux` QOM object for direct evdev capture and forwarding host input device events to the guest.
- **Key symbols/config:** Properties: `evdev`, `grab_all`, `repeat`, `grab-toggle`; `EVIOCGRAB` toggling, key state tracking, auto-detection of REL/ABS/button capabilities.
- **Dependencies:** Linux evdev ioctls (`linux/input.h`), QEMU fd handlers/main loop, input core mapping functions.
- **Integration role:** Host-side low-level input path independent of SDL/GTK frontends.
- **Risks:** Linux-only; grab toggling relies on key-state correctness; partial reads and device errors can drop handler; ScrollLock toggle handling intentionally suppresses guest delivery in specific modes.
- **Study notes:** Grabbing is deferred until all keys are released to avoid “stuck key” behavior.

### `sources/virtualization-containers/qemu/ui/input.c`
- **Purpose:** Core input subsystem: handler registration/selection, event dispatch/sync, queued key delays, QMP `input-send-event`, mouse enumeration/switching.
- **Key symbols/config:** Global handler list, keyboard event queue/timer, `queue_limit` (1024), `qemu_input_find_handler`, replay/runstate gating.
- **Dependencies:** Console lookup, runstate/replay subsystems, QAPI input types/commands, tracing.
- **Integration role:** Central hub used by all UI backends and external input sources.
- **Risks:** Queue overflow drops events silently (free without dispatch); relies on caller sending QCode (except QMP number compatibility); handler ordering affects active device behavior.
- **Study notes:** Separation between `*_send` (replay-aware) and `*_send_impl` (direct dispatch) is key for debugging.

### `sources/virtualization-containers/qemu/ui/kbd-state.c`
- **Purpose:** Tracks per-console keyboard pressed keys and modifiers; filters suspicious key-up events; injects key delay pacing.
- **Key symbols/config:** `QKbdState` bitmaps, modifier derivation (`SHIFT/CTRL/ALT/ALTGR`, lock toggles), `qkbd_state_lift_all_keys`.
- **Dependencies:** Bitmap helpers, input core, console type checks.
- **Integration role:** Used by frontends like SDL to maintain stable modifier/key state across host/guest interactions.
- **Risks:** If callers skip `qkbd_state_key_event`, internal modifier state diverges; lock-key toggle semantics depend on keydown transitions.

### `sources/virtualization-containers/qemu/ui/keymaps.c`
- **Purpose:** Parses keymap files and resolves keysym-to-scancode mappings with modifier-aware disambiguation.
- **Key symbols/config:** `kbd_layout_t`, hash of `keysym -> up to 4 keycodes`, `kbd_layout_new`, `keysym2scancode`, `addupper` handling.
- **Dependencies:** keymap files from QEMU datadir, `name2keysym` tables, `QKbdState` for modifier-aware selection.
- **Integration role:** Shared translator for UI paths using symbolic keysyms (including Barrier and VNC-related mappings).
- **Risks:** Missing/unmapped keysyms warn and return `0`; include directives in keymap files are explicitly unsupported; malformed keymap lines may degrade mapping quality.
- **Study notes:** On keyup, logic prefers keycodes currently marked as pressed to avoid wrong release mapping.

### `sources/virtualization-containers/qemu/ui/keymaps.h`
- **Purpose:** Public interface/macros for keymap/scancode conversion.
- **Key symbols/config:** `SCANCODE_*` flags (`GREY`, `UP`, `SHIFT`, `CTRL`, `ALTGR`), `kbd_layout_t` APIs.
- **Dependencies:** `ui/kbd-state.h`, `Error` usage via function signatures.
- **Integration role:** Contract used by keymap consumers across UI/input modules.
- **Risks:** Bit-flag semantics are subtle; callers must mask/compose correctly.

### `sources/virtualization-containers/qemu/ui/meson.build`
- **Purpose:** Build graph for UI subsystem: generated keymap tables, `libui` static library, backend/module source selection.
- **Key symbols/config:** `keymaps` matrix + `keycodemapdb` code generation, conditional inclusion for `pixman`, `linux`, `vnc`, `spice`, `gtk`, `sdl`, `opengl`, `dbus`.
- **Dependencies:** Meson subprojects/tools (`keycodemapdb`, `gdbus-codegen`, etc.) and feature probes.
- **Integration role:** Determines which UI/input backends are compiled and which sources are linked into system targets.
- **Risks:** Feature-flag combinations can alter runtime capabilities significantly; missing deps suppress modules silently by conditionals.

### `sources/virtualization-containers/qemu/ui/qemu-pixman.c`
- **Purpose:** Pixel format conversion/utilities between pixman, DRM, and QEMU `PixelFormat`; helper image allocation/rendering and shareable memory-backed pixman images.
- **Key symbols/config:** `qemu_pixelformat_from_pixman`, `qemu_drm_format_to_pixman`, `qemu_pixman_check_format`, shareable image creation (`qemu_pixman_image_new_shareable`).
- **Dependencies:** pixman, DRM fourcc headers, memfd/win32 shared memory helpers, trace/error APIs.
- **Integration role:** Common graphics utility layer used by display backends (SPICE, SDL, console paths).
- **Risks:** Format support is whitelist-based; unsupported formats return `0`; incorrect endian/type assumptions can break rendering.

### `sources/virtualization-containers/qemu/ui/qemu-x509.h`
- **Purpose:** Central filename constants for SPICE TLS certificates/keys/CRL.
- **Key symbols/config:** `X509_*_FILE` macros.
- **Dependencies:** Included by SPICE core setup.
- **Integration role:** Provides default cert path components when `-spice tls-port` is used.
- **Risks:** Only names, no validation; real correctness depends on filesystem and runtime options.

### `sources/virtualization-containers/qemu/ui/qemu.desktop`
- **Purpose:** Desktop entry metadata for QEMU application integration.
- **Key symbols/config:** `Name`, `Icon`, `Keywords`, `NoDisplay=true`.
- **Dependencies:** Installed conditionally in build (`have_system`).
- **Integration role:** Packaging/UI integration for desktop environments.
- **Risks:** `NoDisplay=true` hides it from normal app menus unless explicitly surfaced.

### `sources/virtualization-containers/qemu/ui/sdl2-2d.c`
- **Purpose:** SDL2 non-OpenGL rendering path: texture updates, surface switch, refresh/redraw, format acceptance.
- **Key symbols/config:** `sdl2_2d_update/switch/refresh/redraw`, SDL pixel-format mapping from pixman formats.
- **Dependencies:** SDL renderer/texture APIs, console surface helpers.
- **Integration role:** Used when SDL display is active without OpenGL.
- **Risks:** `g_assert_not_reached()` on unexpected formats; full-surface redraw path can be costly on large updates.

### `sources/virtualization-containers/qemu/ui/sdl2-gl.c`
- **Purpose:** SDL2 OpenGL rendering and scanout path, including texture-based scanout and optional dmabuf integration.
- **Key symbols/config:** Context lifecycle (`create/destroy/make_current`), scanout mode toggling, `sdl2_gl_scanout_*`, dmabuf import/release.
- **Dependencies:** SDL GL APIs, QEMU GL helpers (`surface_gl_*`, `egl_fb_*`), optional `CONFIG_GBM`.
- **Integration role:** High-performance SDL backend for OpenGL displays and accelerated scanout.
- **Risks:** Resource/state transitions (scanout vs surface mode) are complex; dmabuf import failures degrade rendering path.

### `sources/virtualization-containers/qemu/ui/sdl2-input.c`
- **Purpose:** SDL keyboard event translation to QEMU QCode + text-console typing support.
- **Key symbols/config:** `sdl2_process_key`, USB scancode map lookup, modifier queries via `QKbdState`.
- **Dependencies:** `qemu_input_map_usb_to_qcode`, text console APIs.
- **Integration role:** Input sidecar for SDL frontend.
- **Risks:** Out-of-range scancodes are ignored; behavior depends on accurate `QKbdState` modifier tracking.

### `sources/virtualization-containers/qemu/ui/sdl2.c`
- **Purpose:** Main SDL UI backend orchestration: window lifecycle, event loop, mouse grab/fullscreen/hotkeys, display listener registration.
- **Key symbols/config:** Global grab/fullscreen state, hotkey combos (`Ctrl-Alt[-Shift]-G` variants), per-console `sdl2_console[]`, OpenGL/2D ops selection.
- **Dependencies:** SDL subsystem, runstate, console/input core, optional X11/EGL/OpenGL paths.
- **Integration role:** End-user local UI frontend for graphical and text consoles.
- **Risks:** Global state across multiple windows can create edge cases; hotkey suppression logic (`ignore_hotkeys`) is subtle; incorrect grab transitions impact usability.
- **Study notes:** Refresh cadence adapts between busy/idle to reduce CPU when idle.

### `sources/virtualization-containers/qemu/ui/shader.c`
- **Purpose:** OpenGL shader helper for texture blit programs and VAO setup.
- **Key symbols/config:** `QemuGLShader`, compile/link helpers, `qemu_gl_run_texture_blit`, init/fini routines.
- **Dependencies:** Epoxy/OpenGL, embedded shader sources in `ui/shader/*.h`.
- **Integration role:** Shared by GL-capable display backends (SDL GL, SPICE GL paths).
- **Risks:** Shader compile/link failures print to stderr and can lead to process exit in caller init flow.

### `sources/virtualization-containers/qemu/ui/spice-app.c`
- **Purpose:** `-display spice-app` mode: configure local SPICE server socket and launch external SPICE client URI.
- **Key symbols/config:** Runtime directory/socket management, custom `chardev-vc` class routing labels to SPICE port FQDNs, forced spice opts (`disable-ticketing`, `unix`, etc.).
- **Dependencies:** GIO app launcher, SPICE chardev backend, QEMU options/module system.
- **Integration role:** Bridges QEMU backend to an external viewer (e.g., virt-viewer) instead of in-process GUI.
- **Risks:** Exits on unsupported options (`full-screen`, `window-close`) and launch failure; cleanup relies on `atexit`.

### `sources/virtualization-containers/qemu/ui/spice-core.c`
- **Purpose:** Core SPICE server integration: option parsing, server init, auth/TLS/SASL setup, migration hooks, QMP query implementation, channel lifecycle events.
- **Key symbols/config:** `qemu_spice_opts`, `core_interface` timer/watch callbacks, `qemu_spice_init`, auth state (`auth`, password expiry), migration notifier.
- **Dependencies:** libspice-server, QEMU runstate/migration/notifier/QMP systems, x509 filename constants.
- **Integration role:** Central SPICE control plane used by display/input SPICE modules.
- **Risks:** Many fatal `exit(1)` paths on misconfiguration; cross-thread callbacks require BQL handling; security posture depends on option combinations (`disable-ticketing`, TLS channels).
- **Study notes:** Supports “local-only” internal spice instance when display interface exists but network spice wasn’t configured.

### `sources/virtualization-containers/qemu/ui/spice-display.c`
- **Purpose:** SPICE display backend implementation (software and GL), including dirty tracking, update command generation, cursor updates, monitor config, and QXL interface callbacks.
- **Key symbols/config:** `SimpleSpiceDisplay`, dirty rect unioning, block-based diffing (`blksize=32`), `dpy_interface`, optional GL scanout/dmabuf pipelines.
- **Dependencies:** SPICE QXL interfaces, pixman, console listener APIs, GL/EGL helpers, mutex/BH/timer infrastructure.
- **Integration role:** Converts QEMU display surfaces/scanout into SPICE commands consumed by clients.
- **Risks:** High complexity and multi-thread interactions (SPICE worker callbacks); several code paths `abort()` in unsupported callback contexts; GL remote paths have fallback/error-sensitive texture/fd flows.
- **Study notes:** Two major modes: software surface diff/copy commands vs GL scanout streaming with blocking/unblocking cadence control.

### `sources/virtualization-containers/qemu/ui/spice-input.c`
- **Purpose:** SPICE input device adapters for keyboard, relative mouse, and absolute tablet.
- **Key symbols/config:** `QemuSpiceKbd` scancode handling (including Pause/emul0), LED synchronization, `QemuSpicePointer` button mapping and absolute-mode notifier.
- **Dependencies:** libspice input interfaces, input core, keymap conversion helpers, mouse mode notifier infrastructure.
- **Integration role:** Feeds SPICE client input into guest via QEMU input queue and switches tablet interface based on active absolute mode.
- **Risks:** Scancode-fragment state machine (`emul0`, pause sequence) must stay consistent; button mask translation is hardcoded.

### `sources/virtualization-containers/qemu/ui/spice-module.c`
- **Purpose:** Defines `qemu_spice` operation table with stubs when SPICE is not built; provides `qmp_query_spice` wrapper under `CONFIG_SPICE`.
- **Key symbols/config:** `using_spice`, stub ops (`init/display_init/migrate_info/...`), dynamic replacement by real ops in `spice-core.c`.
- **Dependencies:** QAPI UI types/commands, error reporting.
- **Integration role:** Module boundary layer that keeps non-SPICE builds linkable while exposing uniform SPICE API hooks.
- **Risks:** Some stubs intentionally abort/assert if called unexpectedly, so call-site gating must remain correct.

