# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglwindow_private.h

Source group: `group-024750-82f9c5044d83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglwindow.c`

- **Purpose**
  - Implements the core `GstGLWindow` abstraction: lifecycle (`open/close/run/quit`), cross-thread message dispatch, draw/resize/event plumbing, and backend selection.
  - Provides a fallback `GstGLDummyWindow` for surfaceless/no-native-window scenarios.

- **Important symbols / configuration**
  - Type system: `G_DEFINE_ABSTRACT_TYPE_WITH_PRIVATE (GstGLWindow, ...)`.
  - Private state: `GMainLoop`, surface size cache, sync message `GMutex/GCond`, `request_output_surface`.
  - Backend factory: `gst_gl_window_new()` chooses implementation by compile-time macros (`GST_GL_HAVE_WINDOW_*`) + env override `GST_GL_WINDOW`.
  - Signals: `mouse-event`, `key-event`, `scroll-event`, `window-handle_changed`.
  - Thread dispatch:
    - Sync: `gst_gl_window_send_message()` + condvar handshake.
    - Async: `gst_gl_window_send_message_async()` via `g_main_context_invoke`.
  - Handle switching: `gst_gl_window_set_window_handle()` runs asynchronously, deactivates/reactivates GL context around native handle update.
  - Dummy backend overrides `get/set_window_handle`, `get_display`, `has_output_surface(FALSE)`.

- **Dependencies**
  - GLib/GObject threading + main loop primitives.
  - GStreamer core object model (`GstObject`, logging, refcounting).
  - `GstGLContext`, `GstGLDisplay`, and platform window subclasses (X11/Wayland/Win32/Cocoa/etc.) gated by config macros.

- **Integration role**
  - Central dispatcher between GL elements and platform-specific window implementations.
  - Ensures window-thread execution for GL/window operations.
  - Emits input/window-change events upstream; supports `GstVideoOverlay` rectangle semantics.

- **Risks / edge cases**
  - Synchronous send can deadlock if called from wrong thread or if main context is not progressing.
  - `window-handle_changed` signal name includes underscore (not hyphen) unlike docs text; API consumers must match exact signal string.
  - `queue_resize` flag is toggled without lock in some paths; potential race visibility concerns.
  - Context activate/deactivate around handle change asserts thread identity; misuse can trigger assertion failures.

- **Study notes**
  - Trace subclasses’ `send_message_async` and `run` behavior to validate thread model.
  - Check where `context_ref` is set/updated (not shown here) to fully understand context ownership.
  - Compare dummy/surfaceless behavior with `has_output_surface` + `request_output_surface` usage in higher layers.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglwindow.h`

- **Purpose**
  - Public API and class contract for `GstGLWindow`.

- **Important symbols / configuration**
  - Public type/macros: `GST_TYPE_GL_WINDOW`, cast/check/lock helpers.
  - Error domain: `GST_GL_WINDOW_ERROR`, `GstGLWindowError`.
  - Callback typedefs: `GstGLWindowCB`, `GstGLWindowResizeCB`.
  - Instance fields (semi-protected ABI): lock, display/context refs, callback slots, `main_context`, private pointer.
  - Virtual methods in `GstGLWindowClass`: native handle ops, draw loop ops, messaging, event handling, render rectangle, viewport control, output surface query.
  - Newer API knobs: `gst_gl_window_set/get_request_output_surface()`.

- **Dependencies**
  - GStreamer core headers plus GL-specific forward/context/display headers.
  - ABI padding (`GST_PADDING`) for forward compatibility.

- **Integration role**
  - Defines extension points for each winsys backend and stable entry points for GL elements/plugins.
  - Serves as shared contract used by both core GL code and backend-specific implementations.

- **Risks / edge cases**
  - Struct fields are exposed in header; external subclassing must preserve thread/lock invariants.
  - Class reserved slots reduced by 2 (`GST_PADDING-2`), so future vfunc growth space is finite.

- **Study notes**
  - Map each vfunc to default implementation in `.c` and platform overrides to understand backend obligations.
  - Verify ABI policy around exposed instance struct vs “opaque” comment.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglwindow_private.h`

- **Purpose**
  - Internal-only header exposing the GL window debug category symbol.

- **Important symbols / configuration**
  - `G_GNUC_INTERNAL extern GstDebugCategory *gst_gl_window_debug;`.

- **Dependencies**
  - GStreamer core logging types/macros.

- **Integration role**
  - Lets internal compilation units share a single debug category without making it public API.

- **Risks / edge cases**
  - Minimal; incorrect visibility settings could break symbol resolution in internal linkage scenarios.

- **Study notes**
  - Confirm all internal users include this header rather than duplicating debug category declarations.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/meson.build`

- **Purpose**
  - Full build orchestration for `gstgl` library and related platform-specific sub-libraries/pkg-config/GIR outputs.

- **Important symbols / configuration**
  - Early gate: `get_option('gl')`; disables entire GL stack if off.
  - Source partitions: core (`gl_sources`), private/platform (`gl_priv_sources`, `gl_x11_sources`, etc.), headers for install and GIR.
  - Feature matrix encoded in `glconf` with many `GST_GL_HAVE_*` macros, later emitted as `gstglconfig.h`.
  - Option parsing:
    - `gl_api` (`opengl`, `gles2`, `auto`)
    - `gl_platform` (`egl`, `glx`, `wgl`, `cgl`, `eagl`, `auto`)
    - `gl_winsys` (x11/wayland/win32/cocoa/surfaceless/etc., `auto`)
  - Dependency probes and fallback logic for OpenGL/GLES/EGL and each winsys.
  - Enforces impossible combos with explicit `error(...)` checks (good guardrails).
  - Generates enum sources (`gl_mkenum.py` + `glib-mkenums`), GIR namespaces (`GstGL`, `GstGLX11`, `GstGLWayland`, etc.), pkg-config metadata.
  - Build succeeds only if at least one API + one platform + one winsys found.

- **Dependencies**
  - Extensive system deps: OpenGL/GLX/GLES/EGL, X11/XCB, Wayland stack, Apple frameworks, Win32 libs, GBM/libdrm/gudev, bcm_host, etc.
  - Tool deps: `wayland-scanner`, `glib-mkenums`, custom scripts.

- **Integration role**
  - Determines which codepaths/macros exist at compile-time; directly controls runtime backend availability used by `gst_gl_window_new()` in `gstglwindow.c`.
  - Produces install-time developer surface: headers, `.pc` files, introspection metadata, override dependencies for subprojects.

- **Risks / edge cases**
  - High combinatorial complexity across OS/toolchain/options; regression risk in rare platform combos.
  - Header include-order compatibility checks (OpenGL + GLES together) can silently drop one API in `auto` mode.
  - Case-insensitive FS workaround (`implicit_include_directories : false`) is critical; misconfiguration can cause wrong `EGL/egl.h` resolution.
  - Optional deps in `auto` mode may unexpectedly disable winsys/features without hard failure.

- **Study notes**
  - For troubleshooting, inspect `summary('GL api/platform/winsys', ...)` output first.
  - Correlate generated `gstglconfig.h` macros with `#if GST_GL_HAVE_WINDOW_*` blocks in runtime factory code.
  - Pay attention to `auto` vs `yes` option semantics; `yes` converts missing deps into hard errors.

