# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/dispmanx/gstglwindow_dispmanx_egl.c

Source group: `group-024753-14cd45add0f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstglwindow_dispmanx_egl.c`

**Purpose**
Implements a `GstGLWindow` backend for Raspberry Pi DispmanX + EGL, handling native window creation/resizing, render-rectangle placement, visibility, and foreign-window embedding.

**Important symbols / behavior**
- `G_DEFINE_TYPE (GstGLWindowDispmanxEGL, ..., GST_TYPE_GL_WINDOW)` registers the backend as a `GstGLWindow` subclass.
- Class vfunc wiring in `gst_gl_window_dispmanx_egl_class_init()`:
  - `open`, `close`, `show`
  - `get_window_handle`, `set_window_handle`
  - `get_display`
  - `set_preferred_size`, `set_render_rectangle`
- `gst_gl_window_dispmanx_egl_new()` only succeeds when display handle type includes `GST_GL_DISPLAY_TYPE_EGL`.
- `gst_gl_window_dispmanx_egl_open()` queries display size via `graphics_get_display_size(0, ...)`; fails with `GST_GL_WINDOW_ERROR_RESOURCE_UNAVAILABLE` if unavailable.
- `gst_gl_window_dispmanx_egl_create_window()` opens DispmanX display and creates an initial hidden `16x16` window when output window is requested.
- `window_resize()` is the core placement/update path:
  - computes destination rect with `gst_video_sink_center_rect`
  - updates or creates DispmanX element (`vc_dispmanx_element_change_attributes` / `vc_dispmanx_element_add`)
  - controls opacity (`visible ? 255 : 0`)
  - calls `gst_gl_window_resize()` after submitting update
- `set_window_handle()` adopts a foreign `EGL_DISPMANX_WINDOW_T`, removing any previously owned native element first.
- `set_render_rectangle()` is async (`gst_gl_window_send_message_async`) and applies changes in GL-thread callback `_set_render_rectangle()`.

**Dependencies**
- GStreamer GL/window internals: `GstGLWindow`, `GstGLDisplay`, async window message API.
- GStreamer video geometry: `GstVideoRectangle`, `gst_video_sink_center_rect`.
- Broadcom/RPi userland APIs: `bcm_host.h`, `vc_dispmanx_*`, `graphics_get_display_size`.
- EGL type linkage via `EGL_DISPMANX_WINDOW_T` and `EGLDisplay`.

**Integration role**
Bridges GStreamer GL rendering lifecycle to Raspberry Pi’s legacy DispmanX compositor path, enabling plugins/pipelines to render to either internally managed DispmanX elements or externally supplied native elements.

**Risks / caveats**
- Platform lock-in: tightly coupled to Broadcom DispmanX APIs (legacy on newer Pi stacks).
- Threading sensitivity: comments and async callback imply GL-thread-only operations for correctness.
- Geometry semantics: `_set_render_rectangle()` resizes using rectangle `w/h`; this couples output size and placement policy and may surprise callers expecting pure crop/placement.
- Resource lifecycle correctness depends on ownership checks (`native.element != foreign.element`) to avoid deleting foreign handles.
- Header guard trailer comment mismatch (`__GST_GL_WINDOW_X11_H__`) is harmless but confusing for maintenance.

**Study notes**
Trace call flow from generic `GstGLWindow` users into these vfuncs, then follow how `window_resize()` translates preferred/render sizes into DispmanX destination/source rectangles. Focus on foreign-vs-native handle ownership and async render-rectangle updates.

---

## `gstglwindow_dispmanx_egl.h`

**Purpose**
Declares the DispmanX EGL `GstGLWindow` type, its instance/class structs, and constructor/window-creation APIs.

**Important symbols / configuration**
- Type macros:
  - `GST_TYPE_GL_WINDOW_DISPMANX_EGL`
  - cast/type-check helpers (`GST_GL_WINDOW_DISPMANX_EGL(...)`, etc.)
- `struct _GstGLWindowDispmanxEGL` fields:
  - base `GstGLWindow parent`
  - `EGLDisplay egldisplay`
  - DispmanX display handle + display dimensions
  - `native` and `foreign` `EGL_DISPMANX_WINDOW_T`
  - `preferred_width/height`, `render_rect`, `visible`
- Public API:
  - `gst_gl_window_dispmanx_egl_new(GstGLDisplay*)`
  - `gst_gl_window_dispmanx_egl_create_window(...)`
- GCC pragmas around `bcm_host.h`:
  - suppress redundant-decls warning
  - force `gnu89-inline`
  - temporary option push/pop to isolate this workaround

**Dependencies**
- GStreamer GL core headers and EGL wrapper headers.
- GStreamer video sink rectangle types.
- Broadcom host header `bcm_host.h`.

**Integration role**
Defines ABI-facing shape of the backend object used by the `.c` implementation and by surrounding GStreamer GL subsystems selecting a platform window backend.

**Risks / caveats**
- Uses legacy GObject class macro patterns (`G_TYPE_INSTANCE_GET_CLASS`) common in older codebases.
- Compiler pragma hacks indicate external-header compatibility friction.
- Direct inclusion of Broadcom types in public struct increases platform/compiler coupling.
- End-of-file comment references X11 guard name, likely copy/paste artifact.

**Study notes**
Treat this header as the contract for state ownership and platform coupling. Compare struct fields directly with mutation sites in `.c` to understand lifecycle invariants (native/foreign element ownership, visibility, sizing state).

