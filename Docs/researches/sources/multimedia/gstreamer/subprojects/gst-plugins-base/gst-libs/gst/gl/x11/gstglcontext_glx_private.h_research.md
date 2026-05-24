# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstglcontext_glx_private.h

Source group: `group-024764-3d22388a2a3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstglcontext_glx.c`
- **Purpose:** GLX-backed `GstGLContext` implementation for X11: chooses visual/FBConfig, creates/destroys GL context, activates it, swaps buffers, and exposes config metadata.
- **Important symbols/config:** `GstGLContextGLXPrivate` (`glx_major/minor`, `context_api`, `fbconfigs`, `glXCreateContextAttribsARB`, `requested_config`); vfuncs wired in `gst_gl_context_glx_class_init`; GLX version split (`<1.3` uses `glXChooseVisual`, otherwise FBConfig path); optional `GLX_ARB_create_context` + OpenGL3 creation loop via `opengl_versions`.
- **Dependencies:** GStreamer GL core (`GstGLContext`, config structure macros), X11/GLX (`Display`, `GLXContext`, `glX*`), X11 error trap helpers from `gstglwindow_x11`.
- **Integration role:** Platform backend used by GstGL on X11/GLX; cooperates with `GstGLWindowX11` (visual/window) and `GstGLDisplayX11` (Display handle).
- **Risks:** Shared-context constraint (commented FIXME: same `Display` required); `requested_config` is stored directly (ownership/lifetime assumptions matter); `gst_gl_context_glx_fill_info()` failure path can leak `fbconfigs` after `glXChooseFBConfig`; extensive debug FBConfig dump may be noisy/expensive.
- **Study notes:** Read alongside generic `GstGLContext` lifecycle to map vfunc call order (`choose_format` → `create_context` → `activate`/draw).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstglcontext_glx_private.h`
- **Purpose:** Internal type/API declaration for GLX context class.
- **Important symbols/config:** `GstGLContextGLX` struct embeds `GstGLContext`, stores raw `GLXContext`, private pointer, padding; internal functions: constructor, proc lookup, current-context query, wrapped-context info fill.
- **Dependencies:** `gstglwindow_x11.h`, `<GL/glx.h>`, GObject type macros.
- **Integration role:** Private contract between GLX context implementation and other X11 GL files.
- **Risks:** Exposes raw native handles internally; correctness depends on strict internal-only usage.
- **Study notes:** Use with `.c` file to track which internals are intentionally exported within module scope.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstgldisplay_x11.c`
- **Purpose:** X11 display backend for `GstGLDisplay`; opens/wraps `Display*`, exposes native handle, and routes XCB events to windows.
- **Important symbols/config:** `foreign_display` ownership flag; `gst_gl_display_x11_new()` opens display and installs `xcb_event_source`; `gst_gl_display_x11_new_with_display()` wraps external display; event routing via `_window_from_event()` + `gst_gl_window_x11_handle_event`.
- **Dependencies:** Xlib/XCB bridge (`XGetXCBConnection`, `XSetEventQueueOwner`), `xcb_event_source`, `GstGLWindowX11`.
- **Integration role:** Root platform object supplying display handle to context/window layers and polling UI/input events into GLib main loop.
- **Risks:** Wrapped-foreign display path does not attach event source here; event delivery may depend on external integration; `_compare_xcb_window` subtraction-based compare can be brittle across type widths.
- **Study notes:** Contrast behavior of “owned display” vs “foreign display” paths when debugging missing input/expose events.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstgldisplay_x11.h`
- **Purpose:** Public X11 display API/type definition.
- **Important symbols/config:** `GstGLDisplayX11` fields (`name`, `display`, `xcb_connection`, `foreign_display`), constructors for named display and wrapped `Display*`.
- **Dependencies:** `<X11/Xlib-xcb.h>`, `gstgldisplay.h`.
- **Integration role:** Entry point for applications/plugins selecting X11 GL display backend.
- **Risks:** Struct is visible in header despite “private” intent; internal fields can be tempting to misuse.
- **Study notes:** API surface is intentionally small; lifecycle semantics come from `.c` finalize behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstglwindow_x11.c`
- **Purpose:** X11 window backend for `GstGLWindow`; creates/reparents/maps windows, processes XCB events, drives draw/resize, and provides X error trapping helpers.
- **Important symbols/config:** `GstGLWindowX11Private` (`preferred size`, `render_rect`, `handle_events`, `internal_colormap`); event masks toggled in `gst_gl_window_x11_handle_events`; async render-rect updates through `gst_gl_window_send_message_async`; draw path `draw_cb` + context swap.
- **Dependencies:** Xlib/XCB event structs, XKB (`XkbKeycodeToKeysym`), GStreamer GL window messaging/thread model.
- **Integration role:** Concrete drawable/event target used by GLX context backend; receives dispatch from `GstGLDisplayX11`.
- **Risks:** Global X error trap state (`TrappedErrorCode`, handler pointer) is process-global and not thread-safe; `XClose` path assumes `visual_info`/resources valid; `XKeysymToString` can return NULL; per-client-message atom lookup alloc/free each event and reply NULL isn’t checked before dereference.
- **Study notes:** Threading model matters: many operations are marshaled to GL thread via `gst_gl_window_send_message*`; inspect caller thread assumptions before modifying.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/gstglwindow_x11.h`
- **Purpose:** Internal/public-ish declaration of X11 window type and helper functions.
- **Important symbols/config:** `GstGLWindowX11` holds native X11 state (`Display`, `Visual`, `Window`, `XVisualInfo`, parent/internal IDs), visibility/running flags, and private data pointer; declares error trap helpers and `gst_gl_window_x11_create_window`.
- **Dependencies:** Xlib/Xutil, GStreamer video + GL window APIs.
- **Integration role:** Shared type contract for display/context modules and event source code.
- **Risks:** Large native-state struct increases coupling; direct field access outside implementation can create fragile dependencies.
- **Study notes:** Cross-check with `.c` to see which fields are mutable at runtime versus setup-only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/x11.h`
- **Purpose:** Convenience umbrella header for GL X11 backend.
- **Important symbols/config:** Re-exports `<gst/gl/gl.h>` and `gstgldisplay_x11.h`.
- **Dependencies:** GStreamer GL core and X11 display header.
- **Integration role:** Simplifies includes for users needing GL + X11 display types.
- **Risks:** Minimal; mostly include-surface management.
- **Study notes:** No logic here; only affects include ergonomics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/xcb_event_source.c`
- **Purpose:** GLib `GSource` wrapper around XCB FD polling, dispatching to X11 display event handler.
- **Important symbols/config:** `XCBEventSource` (`GPollFD`, mask, `display_x11` ptr); `prepare` flushes XCB and blocks (`timeout=-1`), `check` looks at `revents`, `dispatch` calls `gst_gl_display_x11_handle_event`.
- **Dependencies:** GLib main loop, XCB fd APIs, `GstGLDisplayX11` event handler.
- **Integration role:** Bridges X11/XCB event queue into GStreamer/GLib main context.
- **Risks:** Stores raw `display_x11` pointer without explicit ref management in source object; lifetime ordering must remain correct.
- **Study notes:** Helpful pivot point when debugging “events not processed despite valid X connection”.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/x11/xcb_event_source.h`
- **Purpose:** Header for constructing XCB-backed `GSource`.
- **Important symbols/config:** `xcb_event_source_new(GstGLDisplayX11*)`.
- **Dependencies:** GLib object types, `gstgldisplay_x11.h`.
- **Integration role:** Small factory interface consumed by display backend setup.
- **Risks:** None beyond pointer lifetime contract implied by `.c`.
- **Study notes:** Keep in sync with source lifetime semantics in `xcb_event_source.c`.

