# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglcontext_eagl.h

Source group: `group-024754-9f15ce9c13c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglcontext_eagl.h`
- **Purpose**: Declares the iOS EAGL-backed `GstGLContext` subclass interface used by GStreamer GL on Apple mobile platforms.
- **Important symbols/config**:
  - GObject type macros: `GST_TYPE_GL_CONTEXT_EAGL`, cast/check helpers.
  - Types: `GstGLContextEagl`, private struct pointer, class struct with padding for ABI stability.
  - API surface:
    - Constructor: `gst_gl_context_eagl_new()`
    - Layer/render lifecycle: `gst_gl_context_eagl_update_layer()`, `resize()`, `prepare_draw()`, `finish_draw()`
    - Introspection: `gst_gl_context_eagl_get_current_context()`
- **Dependencies**: Core GStreamer (`gst/gst.h`) and GStreamer GL (`gst/gl/gl.h`).
- **Integration role**: Public contract consumed by EAGL window code and GL framework vfuncs.
- **Risks**: Header exposes `gpointer` layer argument (opaque ownership/thread rules not encoded in type system).
- **Study notes**: Pair this with `.m` for ownership semantics and when each lifecycle function must run on GL thread.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglcontext_eagl.m`
- **Purpose**: Implements the EAGL context backend (`GstGLContextEagl`) including context creation, activation, framebuffer setup, resize, swap, and config reporting.
- **Important symbols/config**:
  - Private state: `eagl_context`, `eagl_layer`, `framebuffer`, `color_renderbuffer`, `depth_renderbuffer`.
  - Vfunc bindings in `class_init`: `create_context`, `destroy_context`, `activate`, `swap_buffers`, `get_gl_api`, `get_gl_platform`, `get_config`, etc.
  - Context creation: tries OpenGLES3 first, falls back to OpenGLES2; optional sharegroup from `other_context`.
  - `layer_config_to_structure()`: maps `CAEAGLLayer` drawable format to `GstStructure` config fields (RGBA8 or RGB565).
- **Dependencies**: Objective-C iOS stack (`EAGL`, `QuartzCore`, `UIKit`), OpenGLES2 headers, GStreamer GL internals (`gstglcontext_private.h`), iOS utils/window bridge.
- **Integration role**: Rendering backend for iOS GL windows; window code provides layer, this file manages GL resources bound to that layer and drives buffer presentation.
- **Risks**:
  - OpenGL ES path is explicitly deprecated on iOS (suppressed warnings); long-term platform risk.
  - `activate(FALSE)` unconditionally sets current context to `nil`, which can interfere with nested external context management patterns.
  - `layer_config_to_structure()` only handles known formats; unknown format yields warning/failure.
- **Study notes**:
  - Critical draw path: `prepare_draw()` -> client draw -> `swap_buffers()` -> `finish_draw()`.
  - Ownership uses CoreFoundation/ObjC bridging (`__bridge_retained`, `CFRelease`); verify all retain/release pairs when modifying.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglios_utils.h`
- **Purpose**: Declares iOS utility glue shared by EAGL window/context code.
- **Important symbols/config**:
  - `@interface GstGLUIView : UIView` with `setGstWindow:`.
  - Main-thread invocation helper: `_gl_invoke_on_main(...)`.
  - Layer accessor: `gst_gl_window_eagl_get_layer(...)`.
  - Internal visibility via `G_GNUC_INTERNAL`.
- **Dependencies**: UIKit, GStreamer core, and `gstglwindow_eagl.h`.
- **Integration role**: Bridges GStreamer GL C code with UIKit object lifecycle and thread constraints.
- **Risks**: Internal API only; misuse outside expected threading/ownership conventions could break rendering.
- **Study notes**: Implementation details (async main dispatch, layer class behavior) are in `gstglwindow_eagl.m`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglwindow_eagl.h`
- **Purpose**: Declares the EAGL-specific `GstGLWindow` subclass.
- **Important symbols/config**:
  - GObject type macros for `GstGLWindowEagl`.
  - Public constructor: `gst_gl_window_eagl_new(GstGLDisplay *display)`.
  - Private pointer and class padding for ABI.
- **Dependencies**: GStreamer core and GL headers.
- **Integration role**: Window/system-side half of iOS GL integration; paired with `GstGLContextEagl`.
- **Risks**: Minimal public surface; most behavior hidden in `.m`, so correctness depends on private thread/lifecycle code.
- **Study notes**: Follow `.m` for dispatch queue usage, resize handling, and context message routing.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/eagl/gstglwindow_eagl.m`
- **Purpose**: Implements iOS GL window management: creates/manages `UIView`/`CAEAGLLayer`, handles draw scheduling, resize propagation, and GL-thread callback dispatch.
- **Important symbols/config**:
  - Private fields: external/internal view pointers, `layer`, `gl_queue` (GCD queue), `draw_lock`/`cond`, shutdown flags, `last_context`.
  - Core methods:
    - Window handle wiring: `set_window_handle()`, `_create_gl_window()`, `ensure_window_handle_is_set_unlocked()`
    - Draw pipeline: `gst_gl_window_eagl_draw()` -> `draw_cb()`
    - Async callback execution: `gst_gl_window_eagl_send_message_async()`
    - Layer access: `gst_gl_window_eagl_get_layer()`
  - `GstGLUIView` subclass sets `CAEAGLLayer` class and updates scale in layout/window transitions.
- **Dependencies**: UIKit/QuartzCore/EAGL, GCD (`dispatch_queue_*`), GLib threading primitives, GStreamer GL window/context APIs.
- **Integration role**: Owns UIKit embedding and synchronization, then triggers context-side layer update/resize and buffer swap.
- **Risks**:
  - `_create_gl_window()` assigns `internal_view` with `__bridge_retained` twice; likely over-retain/leak risk.
  - `external_view` ownership is ambiguous: old value is `CFRelease`d, but new `handle` is assigned without explicit retain here.
  - `ensure_window_handle_is_set_unlocked()` unlocks mutex and returns on missing context; caller expectations around lock state must remain consistent.
- **Study notes**:
  - Resize logic uses `contentsScale` and `queue_resize` to keep GL renderbuffers in pixel units.
  - Threading model is split: UIKit mutations on main thread via `_gl_invoke_on_main`, GL callbacks on dedicated GCD queue with explicit `gst_gl_context_activate()`.

