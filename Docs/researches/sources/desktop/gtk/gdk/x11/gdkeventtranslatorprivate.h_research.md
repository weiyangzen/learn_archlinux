# Research: sources/desktop/gtk/gdk/x11/gdkeventtranslatorprivate.h

Source group: `group-010488-d6dc0dee9c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/x11/gdkdisplay-x11.c`
- **Purpose:** Core X11 `GdkDisplay` backend implementation: display open/close lifecycle, X event translation, WM protocol handling, state synchronization, GL backend bootstrap, and X11-specific utilities.
- **Important symbols/config:** `GdkX11Display` type/class setup; `gdk_x11_display_open()`; `_gdk_wm_protocols_filter()`; `gdk_x11_display_translate_event()`; error trap stack (`gdk_x11_display_error_trap_push/pop`); `_NET_WM_*`/`Xdnd*` atom precache list; compile-time feature gates (`HAVE_XKB`, `HAVE_RANDR`, `HAVE_XFIXES`, `HAVE_XSYNC`, `HAVE_XDAMAGE`).
- **Dependencies:** Heavy Xlib + extensions, GLib/GObject, GDK internals (surfaces, seats, keymap, frame clock, profiler), GL/EGL/GLX helper modules, XSettings client.
- **Integration role:** Central coordinator tying event source, translators, screens, DnD/clipboard, startup notification, compositor detection, monitor list, and GL context classes into one backend object.
- **Risks:** Asynchronous X errors and sequence-wrap handling are subtle; WM hint fallbacks rely on compositor/WM behavior details; state transitions (`map/unmap/configure/property`) can regress focus/minimize/tile semantics; trusted/untrusted X client paths diverge.
- **Study notes:** Trace startup path (`open -> screen -> GL -> leader surface -> event source`), then event path (`XNextEvent -> xevent signal -> filters/translators -> synthesized state/events`), then cleanup path (dispose/finalize + trap draining).

## `sources/desktop/gtk/gdk/x11/gdkdisplay-x11.h`
- **Purpose:** Private struct/class declaration for `GdkX11Display` plus key internal function declarations.
- **Important symbols/config:** `struct _GdkX11Display` fields (X connection, extension flags, leader window, atom maps, monitor model, GLX/EGL capability bits, error traps, timing conversion fields); `_gdk_wm_protocols_filter()`, `_gdk_x11_display_error_event()`.
- **Dependencies:** GDK private headers, Xlib types, XI2 device manager type.
- **Integration role:** Defines cross-file state contract used by display/event/drag/drop/GL modules.
- **Risks:** Large mutable state surface; bitfields and extension booleans must remain consistent with runtime probing.
- **Study notes:** Use as the canonical map of X11 backend state ownership when reading other files.

## `sources/desktop/gtk/gdk/x11/gdkdrag-x11.c`
- **Purpose:** X11 drag source implementation (mostly XDND), including drag object lifecycle, target discovery, protocol messaging, pointer grabs, and drag-surface animation.
- **Important symbols/config:** `GdkX11Drag`; protocol enum (`XDND`, `ROOTWIN`); `gdk_x11_drag_handle_status/finished`; `xdnd_send_enter/motion/drop/leave`; root-window cache (`GdkSurfaceCache`); selection owner logic for `"XdndSelection"`.
- **Dependencies:** Xlib/XShape, GDK drag/drop/selection internals, device XI2 querying, async client-message send helper.
- **Integration role:** Source-side counterpart to `gdkdrop-x11.c`; also hooks into display `"xevent"` signal for selection and status messages.
- **Risks:** State machine timing (`MOTION_WAIT`, async send failures) can stall or desync action selection; shape/cache tracking and root child reordering are fragile; grab loss and synthetic cursor re-grabs are edge-case heavy.
- **Study notes:** Follow flow: `drag_begin -> seat grab -> enter/motion loop -> drop/cancel -> selection release/finish animation`.

## `sources/desktop/gtk/gdk/x11/gdkdrop-x11.c`
- **Purpose:** X11 drop target implementation for XDND: enter/leave/position/drop filters, action negotiation, data read via selection streams, and finish/status replies.
- **Important symbols/config:** `GdkX11Drop`; `xdnd_*_filter` dispatch table; `gdk_x11_drop_read_async/read_finish`; `special_targets` conversion map (`UTF8_STRING`, `TEXT`, `STRING`, `COMPOUND_TEXT`); `gdk_x11_drop_status()` and `gdk_x11_drop_finish()`.
- **Dependencies:** Xlib properties/selections, clipboard/selection stream internals, content format conversion, drop/drag core APIs.
- **Integration role:** Destination-side peer of drag module; integrates with display-level `gdk_x11_drop_filter()` and shares in-process fast path when drag is local.
- **Risks:** Action list updates rely on property notifications and may race; data target fallback chain may hide format bugs; timestamp/source-window validation is critical for correctness.
- **Study notes:** Focus on two loops: protocol loop (enter/position/status/drop/finished) and data loop (target selection -> stream open -> conversion).

## `sources/desktop/gtk/gdk/x11/gdkeventsource.c`
- **Purpose:** GLib `GSource` wrapper for X11 event intake, filtering, translation, queueing, and dispatch into GDK events.
- **Important symbols/config:** `GdkEventSource` struct; `prepare/check/dispatch`; `_gdk_x11_display_queue_events()`; translator list handling; filters chain (XSettings, surface cache, WM protocols, DnD); synthetic touch crossing logic.
- **Dependencies:** XPending/XNextEvent/XFilterEvent/GenericEvent cookie API, display/event queue internals, event translator interface, XSettings and DnD filters.
- **Integration role:** Main runtime bridge from raw X events to high-level GDK event queue and emission.
- **Risks:** Filter order affects semantics; generic-event cookie lifetime must be exact; synthetic crossing/focus behavior can produce duplicate/missing focus transitions if altered.
- **Study notes:** Understand event path ordering first; many behavioral bugs are ordering bugs here, not in leaf translators.

## `sources/desktop/gtk/gdk/x11/gdkeventsourceprivate.h`
- **Purpose:** Private API for creating/configuring the X11 event source and translator registration.
- **Important symbols/config:** `gdk_x11_event_source_new`, `gdk_x11_event_source_add_translator`, `gdk_x11_event_source_select_events`, `gdk_event_source_xevent`.
- **Dependencies:** Event translator private interface, X11 display types.
- **Integration role:** Contract used by display/device manager/surface code to hook translators and event masks.
- **Risks:** Internal ABI; signature/order coupling with `gdkeventsource.c`.
- **Study notes:** Small but key for understanding who owns event mask selection responsibilities.

## `sources/desktop/gtk/gdk/x11/gdkeventtranslator.c`
- **Purpose:** Implements the `GdkEventTranslator` interface plumbing and safe wrappers around translator vfuncs.
- **Important symbols/config:** `_gdk_x11_event_translator_translate`, `_get_handled_events`, `_select_surface_events`, `_get_surface`; interface type registration.
- **Dependencies:** GObject interface machinery, X11/GDK event types.
- **Integration role:** Decouples event source from concrete translators (display translator, device manager translator, etc.).
- **Risks:** Missing vfuncs degrade silently to no-op/NULL; translator ordering in caller decides precedence.
- **Study notes:** Read with `gdkeventsource.c` to see how translator short-circuiting is applied.

## `sources/desktop/gtk/gdk/x11/gdkeventtranslatorprivate.h`
- **Purpose:** Private interface definition for X11 event translators.
- **Important symbols/config:** `GdkEventTranslatorIface` with vfuncs for translate/mask selection/surface lookup.
- **Dependencies:** GDK base types and Xlib `Window`/`XEvent`.
- **Integration role:** Shared protocol between event source and any module that translates X events.
- **Risks:** Interface expansion impacts all translator implementations.
- **Study notes:** Use as the minimal contract checklist when inspecting translator implementations.

## `sources/desktop/gtk/gdk/x11/gdkglcontext-egl.c`
- **Purpose:** EGL-specific X11 GL context subclass behavior.
- **Important symbols/config:** `GdkX11GLContextEGL`; make-current swap interval policy (`do_frame_sync` toggled by composited state); native window attach via XID; `gdk_x11_display_get_egl_display()` and version getter.
- **Dependencies:** EGL via epoxy, GDK draw/GL context base, X11 surface APIs.
- **Integration role:** One backend option selected by display GL initialization; complements GLX path.
- **Risks:** Swap interval policy changes can impact frame pacing/latency; assumes compositor status accurately reflects need for sync.
- **Study notes:** Compare against GLX implementation to understand backend-specific frame-sync differences.

## `sources/desktop/gtk/gdk/x11/gdkglcontext-glx.c`
- **Purpose:** GLX-specific context creation, binding, swap/end-frame behavior, damage tracking, and extension capability handling.
- **Important symbols/config:** `GdkX11GLContextGLX`; `gdk_x11_display_init_glx()` extension probing; `gdk_x11_display_create_glx_config()` config scoring; context creation fallback matrix (GL/GLES/legacy); vblank sync controls; optional XDamage + GL fence flow for async visibility.
- **Dependencies:** GLX/epoxy, XDamage/XSync-like GL sync objects, GDK profiler/surface/frame plumbing.
- **Integration role:** Primary mature OpenGL path when EGL strict mode fails or is not preferred; feeds display visual/depth selection.
- **Risks:** Vendor-specific behavior (notably NVIDIA async swap handling) is complex; fence/damage synchronization logic can deadlock or misreport frame completion if assumptions break.
- **Study notes:** Start with init/probing, then realize path, then end-frame swap/damage path; these three determine most rendering correctness issues.

## `sources/desktop/gtk/gdk/x11/gdkglcontext-x11.c`
- **Purpose:** Abstract X11 GL context base class with minimal specialization.
- **Important symbols/config:** `GdkX11GLContext` abstract type; `empty_frame` override stub.
- **Dependencies:** GDK GL context base and X11 headers.
- **Integration role:** Common parent for EGL and GLX subclasses.
- **Risks:** Low direct risk; mostly inheritance wiring.
- **Study notes:** Useful as hierarchy anchor rather than behavior source.

## `sources/desktop/gtk/gdk/x11/gdkglcontext-x11.h`
- **Purpose:** Private declarations for X11 GL context classes and GLX helper entry points.
- **Important symbols/config:** Type macros for base/GLX/EGL subclasses; `gdk_x11_display_init_glx()`, `gdk_x11_surface_destroy_glx_drawable()`.
- **Dependencies:** Xlib, GLX/EGL/OpenGL epoxy headers, GDK private GL/display/surface headers.
- **Integration role:** Header glue connecting display initialization and surface lifecycle to GL backends.
- **Risks:** Cross-module coupling; wrong include/use order can expose backend-specific internals inadvertently.
- **Study notes:** Keep nearby when tracing GL context creation from `gdkdisplay-x11.c` into backend-specific code.

