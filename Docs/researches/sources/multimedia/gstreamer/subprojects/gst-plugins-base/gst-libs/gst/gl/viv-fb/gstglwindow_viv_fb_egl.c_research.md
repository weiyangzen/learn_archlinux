# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/viv-fb/gstglwindow_viv_fb_egl.c

Source group: `group-024759-7a901ecb8597`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstgldisplay_viv_fb.c`
**Purpose**
Implements `GstGLDisplayVivFB`, a `GstGLDisplay` backend that wraps Vivante framebuffer-native display handles for EGL-based GL use in GStreamer.

**Important symbols / configuration**
- `G_DEFINE_TYPE (GstGLDisplayVivFB, ..., GST_TYPE_GL_DISPLAY)`: registers backend type.
- Class hooks:
  - `get_handle -> gst_gl_display_viv_fb_get_handle()`
  - `finalize -> gst_gl_display_viv_fb_finalize()`
- `gst_gl_display_viv_fb_new(gint disp_idx)`: main constructor; calls `fbGetDisplayByIndex`.
- `display->type = GST_GL_DISPLAY_TYPE_VIV_FB`: marks display handle type for downstream compatibility checks.

**Dependencies**
- GObject/GStreamer GL base types.
- Vivante FB/EGL-native API (`fbGetDisplayByIndex` and native display type via EGL headers).
- GStreamer logging/error macros.

**Integration role**
Provides the display object consumed by Viv-FB window/context code; enables `gst_gl_window_viv_fb_egl_new()` to validate handle type and retrieve native display.

**Risks**
- `finalize` intentionally does not destroy native FB display due to driver crash behavior; avoids crashes but can leak display resources.
- Constructor returns `NULL` on open failure but does not unref the freshly created GObject before returning (possible object leak on failure path).

**Study notes**
- This backend is explicitly defensive around Vivante driver lifetime/refcount limitations.
- Handle ownership semantics are non-standard compared with platforms that safely destroy display objects.

---

## `gstgldisplay_viv_fb.h`
**Purpose**
Public/private declaration header for the Vivante framebuffer GL display backend type.

**Important symbols / configuration**
- Type and cast macros: `GST_TYPE_GL_DISPLAY_VIV_FB`, `GST_GL_DISPLAY_VIV_FB(...)`, etc.
- Struct fields:
  - `gint disp_idx`
  - `EGLNativeDisplayType display`
- API: `gst_gl_display_viv_fb_new(gint disp_idx)`.

**Dependencies**
- `<gst/gl/gstgldisplay.h>` for base class.
- `<gst/gl/egl/gstegl.h>` for `EGLNativeDisplayType`.

**Integration role**
Defines ABI surface for creating and type-checking Viv-FB display objects across GL/EGL modules.

**Risks**
- Struct is described as private but layout is exposed in header; external code could rely on internals and create fragility.

**Study notes**
- This is legacy-style GObject header design where “private” is convention, not enforced encapsulation.

---

## `gstglviv-fb.h`
**Purpose**
Convenience umbrella include for the Viv-FB GL backend.

**Important symbols / configuration**
- Includes:
  - `<gst/gl/gl.h>`
  - `<gst/gl/viv-fb/gstgldisplay_viv_fb.h>`

**Dependencies**
- Core GStreamer GL headers plus Viv-FB display header.

**Integration role**
Single include entry point for consumers needing Viv-FB-specific GL display declarations.

**Risks**
- Minimal; mostly compile-time include surface management.

**Study notes**
- No runtime logic; purely header aggregation.

---

## `gstglwindow_viv_fb_egl.c`
**Purpose**
Implements `GstGLWindowVivFBEGL`, a `GstGLWindow` backend that creates/manages Vivante FB native windows and drives rendering/swap via EGL/GL context.

**Important symbols / configuration**
- `G_DEFINE_TYPE (..., GST_TYPE_GL_WINDOW)`.
- Class vfunc overrides:
  - `open`, `close`
  - `get_display`, `get_window_handle`, `set_window_handle`
  - `draw`
  - `set_render_rectangle`
  - `controls_viewport` (returns `TRUE`)
- Constructor: `gst_gl_window_viv_fb_egl_new()` only accepts display type containing `GST_GL_DISPLAY_TYPE_VIV_FB`.
- Native window lifecycle:
  - Create: `fbCreateWindow`
  - Destroy: `fbDestroyWindow` (only if internally owned)
  - Geometry query: `fbGetWindowGeometry`
- Rendering path:
  - `draw_cb()` runs in GL thread via `gst_gl_window_send_message`.
  - Sets GL viewport, invokes `window->draw`, swaps via `gst_gl_context_swap_buffers`.
- Async rectangle update:
  - `gst_gl_window_send_message_async` with `SetRenderRectangleData`.

**Dependencies**
- GStreamer GL window/context infrastructure.
- GL vtable (`GstGLFuncs`) for `GetIntegerv` / `Viewport`.
- Vivante FB window API (`fbCreateWindow`, `fbDestroyWindow`, `fbGetWindowGeometry`).

**Integration role**
Bridges GStreamer GL rendering abstractions to Vivante framebuffer-native windowing; handles ownership of external vs internally created windows and viewport control.

**Risks**
- Potential bug in `draw_cb`: `viewport.h = viewport_dim[2]` (height likely intended as `viewport_dim[3]`), which can distort viewport/scaling.
- `set_window_handle()` destroys existing window unconditionally when `win_id` is set, even before confirming ownership; ownership is tracked but this sequence should be reviewed carefully.
- Rectangle/viewport math depends on top-left vs bottom-left coordinate conversion; incorrect assumptions can cause flipped/offset rendering.
- Relies on message-thread correctness; misuse outside GL thread could cause race/lifecycle issues.

**Study notes**
- Strong emphasis on thread marshaling (`send_message`, async update) to keep GL calls in the right thread.
- Viewport is treated as backend-controlled (`controls_viewport = TRUE`), so upstream components should not assume default viewport behavior.

---

## `gstglwindow_viv_fb_egl.h`
**Purpose**
Type declaration and public API for Viv-FB EGL window backend.

**Important symbols / configuration**
- Type macros for `GstGLWindowVivFBEGL`.
- Instance fields include:
  - `EGLNativeWindowType win_id`
  - `gboolean external_window`
  - `gint window_width, window_height`
  - `GstVideoRectangle render_rectangle`, `viewport`
- APIs:
  - `gst_gl_window_viv_fb_egl_new(GstGLDisplay *display)`
  - `gst_gl_window_viv_fb_egl_create_window(...)`

**Dependencies**
- `<gst/gl/gl.h>`, `<gst/gl/egl/gstegl.h>`.

**Integration role**
Defines backend window state used by `.c` implementation and any internal callers creating Viv-FB GL windows.

**Risks**
- Internal state struct exposed publicly; external mutation could break invariants (`external_window`, viewport/rectangle coherence).

**Study notes**
- Header reveals backend’s ownership and geometry model clearly, useful for tracing rendering/resize behavior end-to-end.

