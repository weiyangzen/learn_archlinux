# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/android/gstglwindow_android_egl.h

Source group: `group-024751-13f344aa591e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/android/gstglwindow_android_egl.c`

**Purpose**
Implements the Android/EGL `GstGLWindow` subclass used by GStreamer GL on Android to store a native window handle, run draw work on the GL thread, handle basic resize detection, and swap EGL buffers.

**Important symbols / behavior**
- `G_DEFINE_TYPE (GstGLWindowAndroidEGL, ..., GST_TYPE_GL_WINDOW)`: registers subclass.
- `gst_gl_window_android_egl_class_init()`: wires virtual methods:
  - `get_display`
  - `get_window_handle`
  - `set_window_handle`
  - `draw`
- `gst_gl_window_android_egl_new(display)`:
  - Requires `GST_GL_DISPLAY_TYPE_EGL` in display handle type.
  - Returns `NULL` if non-EGL display.
- `gst_gl_window_android_egl_set_window_handle()` / `...get_window_handle()`:
  - Stores/returns `native_window` cast via `guintptr`.
- `gst_gl_window_android_egl_draw()`:
  - Schedules `draw_cb` via `gst_gl_window_send_message()` (GL-thread dispatch).
- `draw_cb()`:
  - Reads EGL surface size with `eglQuerySurface`.
  - Calls `gst_gl_window_resize()` when queued resize or dimension change detected.
  - Executes `window->draw` callback if set.
  - Calls `gst_gl_context_swap_buffers()`.
- `gst_gl_window_android_egl_get_display()` currently returns `0`.

**Dependencies**
- GStreamer core (`gst/gst.h`) and GL window/context APIs.
- EGL-specific internals: `gstglcontext_egl_private.h`, `gstegl.h`, `EGLNativeWindowType`, `eglQuerySurface`.
- GLib/GObject type system and object lifetime (`g_object_new`, `gst_object_ref_sink`, `gst_object_unref`).

**Integration role**
Acts as Android-specific window backend under `gst-libs/gst/gl`, bridging generic `GstGLWindow` draw lifecycle to EGL surface/window operations.

**Risks / limitations**
- File TODO explicitly notes missing resize/event-input handling completeness.
- `get_display()` returns `0`, so callers expecting native display handle may get none.
- Uses private EGL context internals (`gstglcontext_egl_private.h`), increasing coupling.
- Correctness depends on draw path being executed on GL thread as noted by comment.

**Study notes**
- Trace call chain from higher-level GL sink/window creation to `gst_gl_window_android_egl_new()`.
- Compare with other platform backends (`x11`, `wayland`, etc.) for expected `get_display()` semantics and event handling patterns.
- Verify how `window_width/window_height` are updated (not visible in this snippet) relative to resize checks.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/android/gstglwindow_android_egl.h`

**Purpose**
Declares the Android EGL GL-window type, class/instance structs, type macros, and constructor for this backend.

**Important symbols / configuration**
- Type macros:
  - `GST_TYPE_GL_WINDOW_ANDROID_EGL`
  - cast/check/get-class macros
- `struct _GstGLWindowAndroidEGL` fields:
  - `GstGLWindow parent`
  - `EGLNativeWindowType native_window` (comment: actually `ANativeWindow`)
  - `gint window_width, window_height`
  - `_reserved[GST_PADDING]` for ABI stability.
- Public API:
  - `GType gst_gl_window_android_egl_get_type(void);`
  - `GstGLWindowAndroidEGL *gst_gl_window_android_egl_new(GstGLDisplay *display);`

**Dependencies**
- `<gst/gl/gl.h>` for base GL/window types.
- `<gst/gl/egl/gstegl.h>` for EGL-native types.

**Integration role**
Defines the ABI surface for the Android EGL window implementation used by the corresponding `.c` file and any internal users in GStreamer GL.

**Risks / limitations**
- `GST_GL_WINDOW_ANDROID_EGL_GET_CLASS` macro uses `GstGLWindowAndroidEGL_Class` token, which appears inconsistent with declared `GstGLWindowAndroidEGLClass`; if used, this could cause compile/type issues.
- Header exposes platform-specific storage (`EGLNativeWindowType`) directly in instance struct, reinforcing backend-specific coupling.

**Study notes**
- Confirm whether `GET_CLASS` macro token mismatch is exercised in build/tests.
- Check whether this header is intended as internal-only or externally consumed ABI in the gst-gl library boundary.

