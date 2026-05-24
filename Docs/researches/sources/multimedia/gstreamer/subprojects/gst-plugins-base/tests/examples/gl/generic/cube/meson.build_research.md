# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cube/meson.build

Source group: `group-024859-d23199615a52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [main.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cube/main.cpp)
- **Purpose**: Standalone GStreamer GL example that renders `videotestsrc` frames as a texture on a rotating cube via `glimagesink` client callbacks.
- **Important symbols/configuration**:
  - `bus_call(...)`: handles `EOS` and `ERROR`, quits `GMainLoop`.
  - `reshapeCallback(...)`: sets viewport/projection on sink resize.
  - `drawCallback(...)`: maps incoming GL-backed video frame (`GST_MAP_GL`), extracts texture ID from `v_frame.data[0]`, draws immediate-mode textured cube, logs FPS once/sec, increments rotation.
  - `g_setenv("GST_GL_API","opengl",FALSE)`: forces legacy desktop OpenGL API.
  - Caps filter: `video/x-raw, format=RGB, 320x240, 25/1`; source `num-buffers=400`.
- **Dependencies**:
  - GStreamer core (`gst_init`, pipeline/bus/state, sample/buffer/caps).
  - GStreamer GL/video APIs (`GstGLContext`, `GstVideoFrame`, `GST_MAP_GL`).
  - Fixed-function OpenGL (`glBegin/glEnd`, matrix stack, `GL_TEXTURE_2D`).
  - GLib main loop and signal system.
- **Integration role**:
  - Test/example under `gst-plugins-base` for `glimagesink` “client-draw/client-reshape” customization path.
  - Demonstrates direct texture consumption from GStreamer GL buffers with custom rendering.
- **Risks / caveats**:
  - Uses deprecated fixed-function OpenGL; explicitly not GL3/GLES2 compatible (also noted by FIXME/env override).
  - `bus` is unreffed after watch install, then reused in error path (`gst_bus_poll`); pipeline likely keeps bus alive, but lifetime/ownership usage is fragile style.
  - Minor resource hygiene gaps: no `g_main_loop_unref(loop)` on exit.
  - Callback signatures use loose pointer types (`void *`) for GL sink/context in reshape; may rely on legacy signal ABI.
- **Study notes**:
  - Good reference for GL texture interop pattern: `gst_video_frame_map(... GST_MAP_GL)` then read texture handle.
  - The commented `gst-launch-1.0` line documents the intended equivalent pipeline and expected flow.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cube/meson.build)
- **Purpose**: Build rule for the `cube` example executable.
- **Important symbols/configuration**:
  - Conditional build: only when `have_cxx` is true.
  - Target: `executable('cube', 'main.cpp', ...)`.
  - `install: false`: test/example binary is not installed system-wide.
- **Dependencies**:
  - Links against `gstgl_dep` and `gstglproto_dep`.
- **Integration role**:
  - Registers this sample in the GL examples set for developer/testing builds.
- **Risks / caveats**:
  - Build silently skipped without C++ compiler support.
  - Dependency availability (`gstgl_dep`, `gstglproto_dep`) is mandatory for this target.
- **Study notes**:
  - Minimal Meson wiring; most behavior is inherited from higher-level project dependency setup.

