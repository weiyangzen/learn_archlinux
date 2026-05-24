# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstgl_cocoa_private.h

Source group: `group-024752-1d3f2c0ff96c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstgl_cocoa_private.h`

- **Purpose:** Private Cocoa bridge header shared inside the macOS GL backend; exposes internal structs/classes and helper entry points not meant as public API.
- **Important symbols/config:** `_GstGLContextCocoaPrivate` stores `CGLPixelFormatObj`, `CGLContextObj` (owned + external), resolved `GstGLAPI`, and `source_id`; `GstGLNSView` Objective‑C view wrapper with public `window_cocoa` and `GstGLCAOpenGLLayer`; `gst_gl_window_cocoa_create_window()`; `_gst_gl_invoke_on_main()` (`G_GNUC_INTERNAL`).
- **Dependencies:** GStreamer core/gl headers, Cocoa (`NSView`, `CALayer`), and local cocoa backend headers (`gstglwindow_cocoa.h`, `gstglcontext_cocoa.h`, `gstglcaopengllayer.h`).
- **Integration role:** Central glue between GObject-side classes and Cocoa-side view/layer/context lifecycle.
- **Risks:** Private struct layout coupling across `.m` files; direct public ivars in Obj‑C class reduce encapsulation; thread correctness depends heavily on `_gst_gl_invoke_on_main`.
- **Study notes:** Track all call sites of `_gst_gl_invoke_on_main` and async message paths first; that defines most lifecycle/threading behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglcaopengllayer.h`

- **Purpose:** Declares `CAOpenGLLayer` subclass used as the actual drawable surface for GstGL on Cocoa.
- **Important symbols/config:** `GstGLCAOpenGLLayer` ivars include weak window ref (`GWeakRef`), optional context ref, created `gl_context`, wrapped `draw_context`, cached bounds/viewport (`expected_dims`), draw/resize callback triplets (cb/data/notify), `can_draw` atomic gate, `queue_resize` flag.
- **Dependencies:** Cocoa `CAOpenGLLayer`, GStreamer GL types/callback typedefs.
- **Integration role:** Receives CA draw callbacks, invokes GStreamer draw/resize callbacks, and manages per-layer shared CGL context creation.
- **Risks:** Manual callback lifecycle + mixed Obj‑C/GObject ownership can leak or UAF if notify ordering breaks.
- **Study notes:** Understand callback setter semantics (`setDrawCallback`, `setResizeCallback`) before modifying event/render flow.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglcaopengllayer.m`

- **Purpose:** Implements layer-driven rendering path and CGL context/pixel-format provisioning for Core Animation.
- **Important symbols/config:**
  - `_init_debug()` one-time debug category init.
  - `initWithGstGLContext:` / `initWithGstGLWindow:` schedule `_context_ready` asynchronously via `gst_gl_window_send_message_async`.
  - `copyCGLPixelFormatForDisplayMask:` prefers pixel format from GstGLContext, fallback to local `CGLChoosePixelFormat`.
  - `copyCGLContextForPixelFormat:` creates shared CGL context, wraps it as `GstGLContext`, fills GL info.
  - `drawInCGLContext:` reconciles CA viewport vs expected viewport, optional resize callback, centers via `gst_video_sink_center_rect`, then draw callback.
- **Dependencies:** CGL APIs, `GstGLContextCocoa` helpers, `GstGLWindow` async messaging, GstVideo rectangle utilities.
- **Integration role:** Critical handoff from Cocoa compositor (`CAOpenGLLayer`) to GStreamer GL draw callbacks with shared-context rendering.
- **Risks:** Complex threading/context activation sequence; early returns can skip cleanup paths; resize/viewport correctness depends on cached `expected_dims` and callback behavior.
- **Study notes:** Validate ownership bridges (`__bridge_retained` + `CFRelease`) and confirm `draw_context` activation/deactivation balance on all error/success paths.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglcontext_cocoa.h`

- **Purpose:** Public type declaration for Cocoa-specific `GstGLContext` subclass.
- **Important symbols/config:** Standard GObject macros for `GST_TYPE_GL_CONTEXT_COCOA`; constructors/helpers `gst_gl_context_cocoa_new`, `gst_gl_context_cocoa_get_current_context`, `gst_gl_context_cocoa_get_pixel_format`, `gst_gl_context_cocoa_dump_pixel_format`.
- **Dependencies:** GStreamer GL core, CGL types exposed through Cocoa/OpenGL headers.
- **Integration role:** Entry point for creating/managing CGL-backed contexts in the GstGL abstraction.
- **Risks:** API exposes raw `CGLPixelFormatObj`; callers must respect retain/release and threading constraints.
- **Study notes:** Pair this header with `.m` virtual method overrides to understand actual behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglcontext_cocoa.m`

- **Purpose:** Implements Cocoa backend for `GstGLContext` (create, activate, destroy, config reporting).
- **Important symbols/config:**
  - Class vfunc wiring: `create_context`, `destroy_context`, `activate`, `get_gl_context`, `get_gl_api`, `get_gl_platform`, `get_config`, `swap_buffers`.
  - `gst_gl_context_cocoa_create_context()` handles API filtering (OpenGL/OpenGL3 only), optional sharing from `other_context`, pixel-format selection/profile handling, CGL context creation, VSync swap interval setup.
  - `cgl_pixel_format_to_structure()` exports GL config fields.
  - `gst_gl_context_cocoa_destroy_context()` releases context + pixel format.
- **Dependencies:** CGL, GstGLDisplay/GstGLWindow Cocoa type checks, private helper `_gst_gl_invoke_on_main` for window creation.
- **Integration role:** Core context provider for all higher-level Cocoa GL window/layer rendering.
- **Risks:** `swap_buffers` is empty (assumes layer/window path manages present); profile/API negotiation tied to compile-time macOS version macros; potential subtle mismatch when sharing external contexts.
- **Study notes:** Follow context creation path alongside window creation call `_gst_gl_invoke_on_main(gst_gl_window_cocoa_create_window, ...)` to understand initialization ordering.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstgldisplay_cocoa.h`

- **Purpose:** Declares Cocoa implementation of `GstGLDisplay`.
- **Important symbols/config:** `GstGLDisplayCocoa` type/macros; `gst_gl_display_cocoa_new()`.
- **Dependencies:** GStreamer display base + forward GL declarations.
- **Integration role:** Represents macOS display handle domain and marks backend type as Cocoa.
- **Risks:** Minimal surface; behavior depends on `.m` initialization semantics (NSApp availability warning).
- **Study notes:** Treat as lightweight type wrapper; real behavior is in constructor/get_handle override.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstgldisplay_cocoa.m`

- **Purpose:** Implements Cocoa display object and returns `NSApp` as native handle.
- **Important symbols/config:** `gst_gl_display_cocoa_init()` sets `display->type = GST_GL_DISPLAY_TYPE_COCOA`; class override `get_handle`; constructor warns if `NSApp == nil`.
- **Dependencies:** Cocoa `NSApp`, GstGLDisplay base class.
- **Integration role:** Ensures the GL stack can detect/select Cocoa backend and retrieve the app handle.
- **Risks:** Only warns (does not enforce) missing `NSApplication`; callers may proceed with undefined GUI behavior if main-thread app setup is wrong.
- **Study notes:** For app integration bugs, check whether host called `[NSApplication sharedApplication]` / `gst_macos_main()` before pipeline setup.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglwindow_cocoa.h`

- **Purpose:** Public declaration of Cocoa `GstGLWindow` subclass used for on-screen embedding/windowing.
- **Important symbols/config:** Type macros, constructor `gst_gl_window_cocoa_new`, draw-thread entry `gst_gl_window_cocoa_draw_thread` declaration.
- **Dependencies:** GstGL window base and display abstractions.
- **Integration role:** Main window abstraction that coordinates Cocoa `NSWindow/NSView` with GstGL callbacks.
- **Risks:** Exposes limited API; many behaviors are private and asynchronous in implementation.
- **Study notes:** Most practical behavior analysis must be done in `.m` (callbacks, view creation, event forwarding, threading).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/cocoa/gstglwindow_cocoa.m`

- **Purpose:** Full Cocoa window backend implementation: window/view creation, embedding into external views, event forwarding, draw/resize scheduling, GL-thread async dispatch.
- **Important symbols/config:**
  - `_GstGLWindowCocoaPrivate`: internal/external view pointers, visibility, preferred size, `view_ready` atomic, GCD `gl_queue`, shutdown/context tracking.
  - Class vfuncs implement open/close/quit/show/draw/resize/async messaging/render rectangle/viewport control.
  - `GstGLNSWindow` subclass handles close behavior and window traits.
  - `GstGLNSView` configures `CAOpenGLLayer` hosting, callback hooks, high-DPI scale, keyboard/mouse/scroll event forwarding to GstGL events.
  - `_gst_gl_invoke_on_main()` marshals callbacks to main thread.
- **Dependencies:** Cocoa/AppKit, QuartzCore CATransaction, CGL via layer integration, GStreamer GL window/context/event APIs, GCD dispatch queues.
- **Integration role:** Orchestrator between application UI thread, GL worker queue, and GstGL rendering callbacks; enables both internal NSWindow and embedding in external NSView.
- **Risks:**
  - Threading complexity (`view_ready`, main-thread UI ops, GL queue async callbacks).
  - Manual bridge-retain/release on Obj‑C pointers needs strict lifecycle pairing.
  - `gst_gl_cocoa_resize_cb` appears to assign `viewport.x` twice (`viewport.x = viewport_dim[1] - visibleRect.origin.y`), likely intended second assignment to `viewport.y`; this looks like a correctness bug.
  - Potential assumptions around `external_view` validity when reparenting subviews.
- **Study notes:** Highest-value deep dive is the render loop chain: `gst_gl_window_cocoa_draw` -> CA layer `drawInCGLContext` -> `gst_gl_cocoa_draw_cb`; then inspect resize path and the possible `viewport.y` typo impact.

