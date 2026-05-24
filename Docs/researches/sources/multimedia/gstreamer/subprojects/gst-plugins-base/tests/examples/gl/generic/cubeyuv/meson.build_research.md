# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cubeyuv/meson.build

Source group: `group-024860-b46822e037b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cubeyuv/main.cpp`

**Purpose**
- Standalone GStreamer GL example that decodes a video file, overlays runtime FPS text, and renders decoded frames as a texture on a rotating OpenGL cube via `glimagesink` client callbacks.

**Important symbols / configuration**
- `bus_call(...)`: Handles `EOS` and `ERROR` messages; stops `GMainLoop`.
- `identityCallback(...)`: Uses `identity` element handoff to compute 1-second video FPS and updates `textoverlay` `"text"`.
- `reshapeCallback(...)`: Sets viewport/projection on sink resize.
- `drawCallback(...)`: Maps incoming GL-backed video frame (`GST_MAP_GL`), extracts texture ID, draws textured cube, logs graphic FPS, unmaps frame.
- `cb_new_pad(...)`: Dynamic pad handler for `decodebin`; links only video pads to `identity`.
- `main(...)` pipeline: `filesrc -> decodebin -(dynamic)-> identity -> textoverlay -> glimagesink`.
- Runtime env forcing legacy API: `GST_GL_API=opengl` (explicitly avoids GL3/GLES2 path).
- Notable element properties:
  - `filesrc.location` from CLI arg.
  - `filesrc.num-buffers=800` (finite playback).
  - `textoverlay.font_desc="Ahafoni CLM Bold 30"`.

**Dependencies**
- GStreamer core + GL stack: `<gst/gst.h>`, `<gst/gl/gl.h>`, `<gst/gl/gstglfuncs.h>`.
- GLib main loop/signals.
- OpenGL fixed-function API (`glMatrixMode`, `glBegin/glEnd`, `GL_TEXTURE_2D`, etc.).
- Elements expected at runtime: `filesrc`, `decodebin`, `identity`, `textoverlay`, `glimagesink`.

**Integration role**
- Test/example app under `gst-plugins-base/tests/examples/gl`: demonstrates app-driven custom GL drawing (`client-draw`) with GStreamer-managed decoded textures.

**Risks / issues**
- Potential use-after-unref bug: `bus` is unreffed right after `gst_bus_add_watch`, but later reused in failure path (`gst_bus_poll(bus, ...)`).
- FPS timestamp math in `identityCallback` assumes valid `GST_BUFFER_TIMESTAMP`; undefined/invalid timestamps are not checked.
- Legacy fixed-function OpenGL path reduces portability/future compatibility.
- Hardcoded font may not exist on target systems.
- Minimal resource cleanup on early returns (`loop` and some refs can leak in error exits).

**Study notes**
- Good reference for `glimagesink` client hooks and GL texture extraction from `GstVideoFrame`.
- Shows decodebin dynamic pad linking pattern for video-only paths.
- Useful for understanding CPU-side overlay text updates + GPU-side custom rendering in one pipeline.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/cubeyuv/meson.build`

**Purpose**
- Build rule for the `cubeyuv` example executable when C++ support is available.

**Important symbols / configuration**
- Guard: `if have_cxx`.
- Target: `executable('cubeyuv', 'main.cpp', ...)`.
- Build deps: `[gstgl_dep, gstglproto_dep]`.
- `install: false` (test/example binary not installed system-wide).

**Dependencies**
- Meson variables must be provided by surrounding project configuration (`have_cxx`, `gstgl_dep`, `gstglproto_dep`).

**Integration role**
- Registers this example in the GL examples build set of `gst-plugins-base`; compile-time inclusion is conditional and lightweight.

**Risks / issues**
- Build silently skipped without C++ compiler.
- Assumes GL and GL protocol deps are already configured correctly upstream.

**Study notes**
- Minimal Meson pattern for optional example binaries linked against GStreamer GL deps.

