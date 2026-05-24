# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxvideo/osxvideosink.m

Source group: `group-025044-f234289d973a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cocoawindow.h`
**Purpose**
- Declares Cocoa/OpenGL view/window classes used by `osxvideosink` to display frames and forward input events.

**Important symbols / configuration**
- `@interface GstGLView : NSOpenGLView`: owns texture state (`pi_texture`, `data`, `width/height`), rendering flags (`fullscreen`, `keepAspectRatio`), navigation bridge (`GstNavigation *navigation`), and thread helpers (`mainThread`).
- Rendering/control methods: `initTextures`, `reloadTexture`, `displayTexture`, `setVideoSize`, `setKeepAspectRatio`, `setFullScreen`.
- Embedding helpers: `addToSuperview`, `haveSuperview`, `removeFromSuperview`.
- `@interface GstOSXVideoSinkWindow : NSWindow`: wraps a `GstGLView` for internal-window mode.

**Dependencies**
- Cocoa (`NSOpenGLView`, `NSWindow`, `NSView`), GLib (`glib.h`), GStreamer navigation (`gst/video/navigation.h`).

**Integration role**
- Objective-C boundary object for the C/GObject sink core (`osxvideosink.m`), enabling macOS-native drawing + event routing.

**Risks**
- Manual memory management and raw buffer pointers increase lifecycle/error risk.
- API surface includes deprecated/fullscreen-era OpenGL behaviors.

**Study notes**
- Header shows clear split: rendering (`GstGLView`) vs container window (`GstOSXVideoSinkWindow`), used by overlay/embed workflows.

---

## `cocoawindow.m`
**Purpose**
- Implements OpenGL-based frame presentation, aspect-ratio math, fullscreen switching, and mouse/keyboard event forwarding to `GstNavigation`.

**Important symbols / configuration**
- `gst_keycode_to_keyname()`: Carbon virtual-key to GStreamer key-name mapping.
- `GstGLView` lifecycle: `initWithFrame` -> `initTextures` -> `displayTexture`/`drawRect`.
- Texture format path: `GL_TEXTURE_RECTANGLE_EXT` + `GL_YCBCR_422_APPLE` + `GL_UNSIGNED_SHORT_8_8_APPLE`.
- Geometry handling in `reshape` computes `drawingBounds` with backing scale factor.
- Event bridge: `sendMouseEvent`, `sendKeyEvent`, `sendModifierKeyEvent`.
- Thread-marshalling for view hierarchy ops: `performSelector:onThread:`.

**Dependencies**
- Cocoa, OpenGL (legacy immediate mode), Carbon keycodes, GStreamer logging/navigation.

**Integration role**
- Receives copied raw UYVY data from sink object, uploads via `glTexSubImage2D`, draws into NSOpenGL context, and emits upstream navigation input.

**Risks**
- Legacy/deprecated OpenGL path (`lockFocusIfCanDraw`, immediate mode) may break or degrade on newer macOS.
- Key mapping likely typo: `kVK_ANSI_O` returns `"0"` (zero), not `"o"`.
- Potential threading sensitivity around context usage and UI-thread-only Cocoa operations.
- Uses `mainScreen` scale factor, which may be inaccurate for multi-display/view-host scenarios.

**Study notes**
- Data path is CPU copy -> OpenGL texture upload every frame; simple but not zero-copy.
- Input coordinate conversion includes Y inversion before navigation event emission.

---

## `meson.build`
**Purpose**
- Defines conditional build for the `osxvideo` plugin library on macOS.

**Important symbols / configuration**
- Sources: `osxvideosink.m`, `cocoawindow.m`; headers registered in `plugin_sources`.
- Platform gate: exits unless `host_system == 'darwin'` and `subsystem == 'macos'`.
- Required deps: Apple frameworks `OpenGL` and `Cocoa`; Objective-C language support.
- Compiler flags: Objective-C adds `-Wno-deprecated-declarations` due to deprecated APIs.

**Dependencies**
- Meson, GStreamer build vars (`gstvideo_dep`, `gst_plugins_good_args`, `plugins_install_dir`), Apple frameworks.

**Integration role**
- Produces `gstosxvideo` plugin binary and appends to global `plugins` only when toolchain/platform checks pass.

**Risks**
- Hard dependency on deprecated OpenGL framework; future SDK/platform changes could disable build/runtime.
- Silence flag can hide deprecation pressure that should eventually drive migration.

**Study notes**
- Build script explicitly acknowledges deprecations, indicating technical debt is known/intentional.

---

## `osxvideosink.h`
**Purpose**
- Declares the GStreamer element type and Objective-C helper objects bridging sink logic to Cocoa window/view operations.

**Important symbols / configuration**
- GObject type macros for `GstOSXVideoSink`.
- `GstOSXWindow`: runtime window/view state (`internal`, `closed`, `gstview`, `win`).
- `GstOSXVideoSink`: contains `GstVideoSink` base, window pointer, sink Objective-C object, `superview`, `keep_par`, `GstVideoInfo`.
- Class static-ish fields: run-loop state enum and `ns_app_thread`.
- ObjC helper classes:
  - `GstBufferObject` wraps `GstBuffer*` with retain/release semantics.
  - `GstWindowDelegate` handles window-close callbacks.
  - `GstOSXVideoSinkObject` performs UI-thread actions (`createInternalWindow`, `resize`, `showFrame`, `setView`, `destroy`).

**Dependencies**
- GStreamer video/video-sink APIs, Cocoa/ObjC runtime, local `cocoawindow.h`.

**Integration role**
- Contract layer tying C-side element lifecycle/state to ObjC-side UI and rendering actions.

**Risks**
- Mixed C/ObjC ownership model is error-prone if reference discipline drifts.
- `run_loop_state` and `ns_app_thread` are class-level shared state, requiring careful multi-instance behavior.

**Study notes**
- API signals both embedding (`setView`) and standalone internal window support.

---

## `osxvideosink.m`
**Purpose**
- Implements `osxvideosink` GStreamer element: caps negotiation, state transitions, window/view creation, frame copying/display, overlay embedding, and navigation event handling.

**Important symbols / configuration**
- Pad caps: only raw `UYVY` (or `YUY2` on big-endian), with width/height/framerate ranges.
- Thread helper: `gst_osx_video_sink_call_from_main_thread`.
- Window lifecycle: `gst_osx_video_sink_osxwindow_create/destroy/resize`.
- State transitions:
  - `READY->PAUSED`: create view/window.
  - `PAUSED->READY`: destroy resources.
- Frame path in `showFrame:`:
  - map `GstVideoFrame`,
  - line-by-line memcpy into GL texture buffer (`sizeof(short)` per pixel pair format),
  - trigger `displayTexture`.
- Overlay interface: `set_window_handle` stores NSView for embedding.
- Navigation interface: rescales pointer coordinates based on drawing bounds/aspect handling, pushes navigation event upstream or posts bus message fallback.
- Properties:
  - `embed` deprecated no-op.
  - `force-aspect-ratio` toggles aspect-preserving draw bounds.

**Dependencies**
- GStreamer core/video/overlay/navigation APIs, Cocoa runtime/app kit, local OpenGL view/window classes.

**Integration role**
- Plugin entrypoint (`GST_PLUGIN_DEFINE`) registering `osxvideosink`; acts as macOS-native renderer in GStreamer pipelines and integrates with host app NSView embedding.

**Risks**
- Requires active main-thread NSRunLoop; warns if missing.
- Extensive manual memory/thread coordination across C + ObjC boundaries.
- CPU copy per frame + legacy OpenGL upload path may limit performance.
- Internal window close emits `RESOURCE/NOT_FOUND` error, which can terminate/interrupt pipelines depending on app policy.

**Study notes**
- Architecture is intentionally split: GStreamer element does scheduling/state; ObjC helper object executes UI-thread Cocoa actions.
- Event handling path is robust: unhandled navigation events are surfaced via bus message for app-level handling.

