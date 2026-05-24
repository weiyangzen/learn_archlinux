# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filtervideooverlay/meson.build

Source group: `group-024866-d63ccde76035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filtervideooverlay/main.cpp`

- **Purpose:** GTK + GStreamer GL example app showing `GstVideoOverlay` embedding into a GTK drawing area, with a simple OpenGL filter chain (`videotestsrc -> glupload -> glfiltercube -> glimagesink`) and manual pipeline state controls.
- **Important symbols/configuration:**  
  - `create_window(...)`: bus sync handler for `prepare-window-handle`; binds sink overlay to GTK widget via `gst_video_overlay_set_gtk_window(...)` and sets render rectangle.  
  - `resize_cb(...)` + `expose_cb(...)`: keep overlay rendering correct on resize/expose while paused/ready.  
  - `end_stream_cb(...)` and `destroy_cb(...)`: stop pipeline, unref, quit GTK loop on EOS/error/window close.  
  - State button callbacks call `gst_element_set_state(...)` for `NULL/READY/PAUSED/PLAYING`.  
  - Caps are fixed to `video/x-raw, 640x480, framerate=25/1, format=RGBA` for link from `videotestsrc` to `glupload`.
- **Dependencies:** GTK (`gtk/gtk.h`, `gdk/gdk.h`), GStreamer core/video overlay APIs, helper header `../gstgtk.h`, optional X11 (`XInitThreads()` when `HAVE_X11`), GL plugins (`glupload`, `glfiltercube`, `glimagesink`), `videotestsrc`.
- **Integration role:** Test/example under gst-plugins-base GL GTK examples; demonstrates bus sync handling, overlay window hookup, render rectangle updates, and interactive state transitions for debugging/validation of GL video embedding behavior.
- **Risks / caveats:**  
  - `slider_fps_cb` only formats UI text; it does not change pipeline framerate despite comment claiming dynamic change.  
  - `error`/`details` from `gst_message_parse_error/warning` are printed but not freed (`g_error_free`, `g_free`) in shown code.  
  - `pipeline` is unref’d in multiple shutdown paths; callback ordering could make lifecycle fragile if additional callbacks fire after teardown.  
  - No element-null checks after `gst_element_factory_make`; missing plugins would lead to later failures.
- **Study notes:** Focus on how `prepare-window-handle` is handled synchronously, why `draw/configure-event` call overlay APIs, and how caps-filtered linking is used to constrain upstream format before GL stages.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filtervideooverlay/meson.build`

- **Purpose:** Builds the example executable `filtervideooverlay` from `main.cpp` for test/examples (not installed).
- **Important symbols/configuration:**  
  - `cpp_args : [gst_plugins_base_args]` applies project-wide C/C++ compile flags.  
  - `include_directories: [configinc, libsinc]` injects generated/config and library include paths.  
  - `dependencies : [gstgtkhelper_dep, x11_dep]` links GTK helper integration plus X11 support dependency.
- **Dependencies/integration role:** Connects this sample to the gst-plugins-base Meson dependency graph and helper abstraction layer (`gstgtkhelper_dep`) required by `gstgtk.h`-style window/overlay integration.
- **Risks / caveats:** Build success depends on availability/configuration of `x11_dep` and GTK helper dependency in the parent project; disabled/missing GL/X11 features may make the sample unavailable or nonfunctional at runtime.
- **Study notes:** This file is intentionally minimal; most behavior is centralized in parent Meson options and shared dependency objects, so understanding top-level GL/GTK feature options is necessary for full build-path tracing.

