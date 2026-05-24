# Research: sources/virtualization-containers/qemu/ui/display-surface.c

Source group: `group-037006-fc29203c08dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/ui/dbus-display1.xml`
- **Purpose:** D-Bus interface contract for QEMU Display1 (VM metadata, consoles, input injection, listener callbacks, clipboard, audio, chardev streams).
- **Important symbols/config:** Interfaces like `org.qemu.Display1.VM`, `.Console`, `.Listener`, `.Clipboard`, `.Audio`, `.Chardev`; capability discovery via `Interfaces` properties; OS-conditional blocks via `<?if $(env.HOST_OS)...?>`; typed args (`h` FD, `ay` byte arrays, `ah` FD arrays).
- **Dependencies:** Generated into GLib/GDBus stubs (`ui/dbus-display1.h`), consumed by server (`dbus.c`, console/chardev code) and client/listener side (`dbus-listener.c`).
- **Integration role:** Canonical ABI between QEMU and D-Bus clients for display/audio/clipboard/serial-like streams, including zero-copy paths (DMABUF/shared map/D3D11).
- **Risks:** Version skew (older peers lack `Interfaces`), platform divergence (Unix vs Win32 map semantics), large payload paths (`Scanout`/`Update`) and race-prone clipboard serial ownership.
- **Study notes:** Track fast paths first: `ScanoutDMABUF*`, `ScanoutMap`, `Update*`; then control/input methods; finally bidirectional interfaces (`Clipboard`, audio listeners).

### FILE: `sources/virtualization-containers/qemu/ui/dbus-error.c`
- **Purpose:** Registers QEMU D-Bus display error domain and maps internal enum errors to public D-Bus error names.
- **Important symbols/config:** `dbus_display_error_entries[]`, `DBUS_DISPLAY_N_ERRORS` static assert, `dbus_display_error_quark()`.
- **Dependencies:** GLib `g_dbus_error_register_error_domain`; enum constants from `dbus.h`.
- **Integration role:** Ensures consistent error replies (`org.qemu.Display1.Error.*`) across D-Bus method handlers.
- **Risks:** Enum/table mismatch would break mapping (guarded by static assert).
- **Study notes:** Use this file when tracing how `Error **errp` becomes wire-visible D-Bus errors.

### FILE: `sources/virtualization-containers/qemu/ui/dbus-listener.c`
- **Purpose:** Implements D-Bus display listener object that forwards QEMU display updates/cursor/mouse/GL scanout to a peer listener over D-Bus.
- **Important symbols/config:** `DBusDisplayListener` state (`proxy`, `map_proxy`, `scanout_dmabuf_v2_proxy`, `d3d11_proxy`, `ds_share`), ops tables `dbus_dcl_ops`/`dbus_gl_dcl_ops`, serial discard filter (`display_serial_to_discard`, `cursor_serial_to_discard`), share kinds (`NONE/MAPPED/D3DTEX`).
- **Dependencies:** QEMU console/display APIs, pixman, EGL/GL helpers, DMABUF helpers, GLib/GDBus, Win32 D3D11+handle duplication paths.
- **Integration role:** Core runtime bridge between local rendering pipeline and remote D-Bus client capabilities (`Interfaces`-based proxy setup, map vs raw vs DMABUF vs D3D texture path selection).
- **Risks:** Complex platform branches, async GL block/unblock correctness, handle/fd lifecycle, stale outbound message suppression correctness, DMABUF multi-plane fallbacks.
- **Study notes:** Read in flow order: constructor/setup → `dbus_gfx_update` path split → GL scanout callbacks → message filter; then inspect Win32 and GBM specializations.

### FILE: `sources/virtualization-containers/qemu/ui/dbus-module.c`
- **Purpose:** Default/stub module state for D-Bus display ops when full D-Bus display isn’t active.
- **Important symbols/config:** `using_dbus_display`, stub `qemu_dbus_display_add_client()` returns “not enabled”, global `qemu_dbus_display` ops table.
- **Dependencies:** `ui/dbus-module.h`, QAPI error utilities.
- **Integration role:** Safe fallback wiring so callers can invoke ops even before `dbus.c` overrides them during module registration.
- **Risks:** Minimal; main risk is caller assumptions that add-client must exist.
- **Study notes:** Pair with `register_dbus()` in `dbus.c` to see override lifecycle.

### FILE: `sources/virtualization-containers/qemu/ui/dbus.c`
- **Purpose:** Main D-Bus display backend implementation and registration (object creation, bus/p2p setup, console export, audio/chardev/clipboard integration).
- **Important symbols/config:** `DBusDisplay` lifecycle (`dbus_display_init/finalize/complete`), p2p add-client async accept path, display options (`addr`, `p2p`, `audiodev`, `gl-mode`), `register_dbus()`, `early_dbus_init()`, chardev VC subclass with encoding (`TYPE_CHARDEV_VC`).
- **Dependencies:** QOM/object model, GDBus object manager server, audio backend hooks, console subsystem, optional EGL/OpenGL.
- **Integration role:** Backend entrypoint for `-display dbus`; exports `/org/qemu/Display1/*`, owns bus name `org.qemu`, and wires client connection handling for peer-to-peer mode.
- **Risks:** Mode conflicts (`addr`+`p2p`), async cancellation races for add-client, coupling to audio backend capabilities, GL availability/initialization paths.
- **Study notes:** Trace startup path: `early_dbus_init` → `dbus_init` → object complete; then separately study p2p `dbus_display_add_client()`.

### FILE: `sources/virtualization-containers/qemu/ui/dbus.h`
- **Purpose:** Shared declarations/types for D-Bus display subsystem.
- **Important symbols/config:** `DBusDisplay`, `DBusDisplayConsole`, `DBusDisplayListener`, `DBusChardev` structs; notifier/event types; exported ops and init/fini prototypes.
- **Dependencies:** QOM, console, clipboard, socket chardev, generated `ui/dbus-display1.h`.
- **Integration role:** Contract between `dbus.c`, listener/console/chardev/clipboard units.
- **Risks:** Struct field evolution requires synchronized users; cross-platform members gated by `#ifdef WIN32`.
- **Study notes:** Use as index for subsystem ownership and callable entrypoints before diving into .c files.

### FILE: `sources/virtualization-containers/qemu/ui/display-surface.c`
- **Purpose:** DisplaySurface allocation helpers, shared-handle setup, placeholder surface drawing, and cleanup.
- **Important symbols/config:** `qemu_create_displaysurface*`, `qemu_displaysurface_set_share_handle`, `qemu_free_displaysurface`, `QEMU_ALLOCATED_FLAG`, `SHAREABLE_NONE`.
- **Dependencies:** pixman and QEMU pixman shareable image utilities; VGA font helpers for placeholder text.
- **Integration role:** Base 2D framebuffer object used by UI backends and D-Bus listener/map sharing paths.
- **Risks:** Share handle expected set once (`assert`), ownership semantics around externally provided data buffers.
- **Study notes:** Important for understanding where `surface->share_handle` originates for map-based scanout.

### FILE: `sources/virtualization-containers/qemu/ui/dmabuf.c`
- **Purpose:** Container and accessor/mutator API for `QemuDmaBuf` metadata/fds.
- **Important symbols/config:** Plane arrays (`fd/offset/stride`), geometry (`x/y/width/height/backing_*`), format (`fourcc/modifier`), sync/fence state.
- **Dependencies:** POSIX fd ops (`dup`, `close`), `ui/dmabuf.h`.
- **Integration role:** Shared data model bridging GL/EGL exporters/importers and UI backends (GTK, D-Bus, headless).
- **Risks:** Caller-managed lifecycle (must close fds), `get_*` returns fixed array sizes so callers must honor `num_planes`.
- **Study notes:** Distinguish “metadata object lifetime” from “fd lifetime” (`qemu_dmabuf_free` vs `qemu_dmabuf_close`).

### FILE: `sources/virtualization-containers/qemu/ui/egl-context.c`
- **Purpose:** Thin EGL context wrapper for create/destroy/make-current.
- **Important symbols/config:** Core vs GLES attribute lists selected by `qemu_egl_mode`; shared context parameter for resource sharing.
- **Dependencies:** global EGL state from helpers (`qemu_egl_display`, `qemu_egl_config`), error logging.
- **Integration role:** Common utility used by D-Bus, GTK EGL, and headless EGL context ops tables.
- **Risks:** Context creation failures surfaced only at runtime; requires prior EGL display/config init.
- **Study notes:** Keep with `egl-helpers.c` to understand initialization preconditions.

### FILE: `sources/virtualization-containers/qemu/ui/egl-headless.c`
- **Purpose:** Headless GL display backend that consumes scanout/cursor updates and writes composed pixels back to console surface.
- **Important symbols/config:** `egl_dpy`, listener ops `egl_ops`, scanout texture/DMABUF handling, cursor blending, `egl_scanout_flush`.
- **Dependencies:** EGL helpers, shader helpers, console GL context registration, optional GBM DMABUF path.
- **Integration role:** Allows OpenGL rendering without visible window by blitting/reading into software surfaces for downstream consumers.
- **Risks:** Readback overhead (`egl_fb_read`), ordering around DMABUF texture import/release, reliance on GL availability.
- **Study notes:** Follow init (`early_egl_headless_init`) then per-console listener registration and flush pipeline.

### FILE: `sources/virtualization-containers/qemu/ui/egl-helpers.c`
- **Purpose:** Central EGL utility layer: display/context init, framebuffer helpers, texture blit/read, DMABUF import/export, sync/fence helpers.
- **Important symbols/config:** Globals `qemu_egl_display/qemu_egl_config/qemu_egl_mode`, `egl_fb_*` API, platform init (`qemu_egl_init_dpy_*`), `egl_init`, GBM rendernode path, ANGLE D3D detection on Win32.
- **Dependencies:** EGL/OpenGL/Epoxy, DRM/GBM (Linux), optional Win32 extensions, `QemuDmaBuf`.
- **Integration role:** Shared foundation used by all GL-capable UI backends (GTK, D-Bus, headless).
- **Risks:** Extension-dependent behavior, platform-specific fallbacks, fence/sync correctness for DMABUF flow control.
- **Study notes:** This is the key abstraction boundary between QEMU UI code and platform GL/EGL capability matrix.

### FILE: `sources/virtualization-containers/qemu/ui/gtk-clipboard.c`
- **Purpose:** Bridges GTK clipboard selections with QEMU clipboard subsystem.
- **Important symbols/config:** `gd_clipboard_notify`, `gd_owner_change`, request callbacks, selection mapping (`CLIPBOARD/PRIMARY/SECONDARY`), owner flags (`cbowner`).
- **Dependencies:** GTK clipboard APIs, QEMU clipboard peer/info/request APIs, main loop waiting for data.
- **Integration role:** Enables host<->guest clipboard synchronization in GTK UI.
- **Risks:** Blocking wait loop in `gd_clipboard_get_data`, ownership races (explicitly handled), limited type support (text-centric).
- **Study notes:** Understand dual direction: local owner change triggers `qemu_clipboard_update`; remote updates set GTK clipboard provider callbacks.

### FILE: `sources/virtualization-containers/qemu/ui/gtk-egl.c`
- **Purpose:** EGL-based OpenGL rendering path for GTK (mainly non-`GtkGLArea`, historically X11 path).
- **Important symbols/config:** Scanout mode toggle, `gd_egl_*` callbacks, EGL surface/context per VC, DMABUF fence handling via `draw_submitted` + fd handlers.
- **Dependencies:** GTK window/X11 integration, EGL helpers, shader/surface helpers, optional GBM.
- **Integration role:** One GTK GL backend option used when `gtk_use_gl_area` is false.
- **Risks:** Context/surface lifecycle complexity on tab detach/realize, fence timeout/flush ordering, coordinate transforms with scaling.
- **Study notes:** Compare with `gtk-gl-area.c`; they solve same responsibilities via different GTK GL primitives.

### FILE: `sources/virtualization-containers/qemu/ui/gtk-gl-area.c`
- **Purpose:** Modern GTK OpenGL path using `GtkGLArea`.
- **Important symbols/config:** `gd_gl_area_*` callbacks, scanout mode and DMABUF handling, context creation with requested version validation.
- **Dependencies:** GTK GLArea/GDK GL context APIs, QEMU GL texture helpers, optional GBM fence integration.
- **Integration role:** Preferred GL rendering path on Wayland/Win32 GTK setups (selected in early init logic).
- **Risks:** Known Wayland corruption caveat in refresh path (documented and intentionally avoids forced draw), DMABUF draw-submission state handling.
- **Study notes:** Key difference from EGL path is context ownership by GTK and render scheduling via `gtk_gl_area_queue_render`.

### FILE: `sources/virtualization-containers/qemu/ui/gtk.c`
- **Purpose:** Main GTK frontend: window/menu creation, console tabs, input handling, rendering dispatch, grab logic, scaling/fullscreen behavior, optional VTE consoles.
- **Important symbols/config:** `GtkDisplayState`/`VirtualConsole` flows, listener ops (`dcl_ops`, `dcl_gl_area_ops`, `dcl_egl_ops`), grab/hotkeys, coordinate model docs, early GL backend selection (`gtk_use_gl_area`).
- **Dependencies:** GTK/GDK/Cairo/Pixman, QEMU console/input/runstate/QMP hooks, optional OpenGL/VTE/Win32 specifics.
- **Integration role:** Primary desktop UI integration layer; hosts both 2D and GL paths and mediates user input to QEMU devices.
- **Risks:** Large state machine with many event handlers, platform-conditional behavior, grab edge cases, scaling math and redraw correctness.
- **Study notes:** Start with `early_gtk_display_init` and `gtk_display_init`, then trace one VC lifecycle (init → listener callbacks → draw/input events).

