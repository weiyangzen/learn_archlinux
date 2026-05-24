# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/sdl/sdlshare2.c

Source group: `group-024874-fd89e159ea2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/sdl/meson.build`

**Purpose**
- Conditionally builds SDL-based GL sharing examples (`sdlshare`, `sdlshare2`) in gst-plugins-base test examples.

**Important Symbols / Configuration**
- `sdl_dep = dependency('sdl2', version : '>=2.0', required : get_option('examples'))`
  - SDL2 is only hard-required when Meson option `examples` is enabled.
- `have_sdl_gl` gate:
  - Requires `build_gstgl`.
  - Requires GL API includes `gl`.
  - Requires platform contains `glx` or `wgl`.
  - Requires winsys contains `x11` or `win32`.
- Executables are `install: false` (example/test artifacts, not installed system binaries).

**Dependencies**
- Build-time/runtime link deps: `gst_base_dep`, `gstgl_dep`, `sdl_dep`, `gl_dep`, `glx_dep`.
- Platform sensitivity is explicit (`glx`/`wgl`, `x11`/`win32`).

**Integration Role**
- Acts as feature gate preventing unsupported GL/SDL combinations from building these examples.
- Keeps examples aligned with gst-gl platform matrix.

**Risks**
- Dependency list always includes `glx_dep` even when WGL path is used; may rely on higher-level Meson setup to keep this safe.
- Gate excludes non-GLX/WGL backends (e.g., EGL-only environments), so examples won’t build there.

**Study Notes**
- Good reference for how gst-plugins-base constrains example compilation by GL API/platform/winsys capabilities rather than only library presence.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/sdl/sdlshare.c`

**Purpose**
- Demonstrates sharing an SDL-created OpenGL context with a GStreamer GL pipeline using `appsink`, then custom-rendering GL textures plus additional geometry.

**Important Symbols / Configuration**
- `render_caps`: fixed `video/x-raw(memory:GLMemory), format=RGBA, 320x240, 30fps, texture-target=2D`.
- Global GL/GStreamer objects:
  - `sdl_context`, `gst_context`, `sdl_gl_display`.
  - Shader/VBO/VAO state for textured quad + colored triangle.
- Pipeline string:
  - `videotestsrc ! glupload name=upload ! gleffects effect=5 ! appsink name=sink`.
- Context handoff via bus sync callback (`sync_bus_call`) handling:
  - `GST_GL_DISPLAY_CONTEXT_TYPE`
  - `"gst.gl.app_context"` (wrapped SDL GL context).
- Frame transport:
  - `on_new_sample()` maps GLMemory frames (`GST_MAP_GL`) and uses `GstGLSyncMeta` for cross-context sync.
  - `queue_input_buf` / `queue_output_buf` async queues manage producer-consumer buffering.
- Rendering:
  - `InitGL()` compiles GLSL shaders (`gst_gl_shader_new_link_with_stages`) and sets VAO/VBO/IBO.
  - `DrawGLScene()` draws triangle + textured quad and swaps SDL buffers.

**Dependencies**
- SDL2 + OpenGL (+ GLX/X11 on non-Windows).
- GStreamer core, gst-gl, gst-video mapping APIs.
- Uses `gst/gl/x11/gstgldisplay_x11.h` on Linux/X11 path.

**Integration Role**
- Example of low-level gst-gl interop pattern: app-owned window/context, pipeline-owned GL texture production, explicit sync/meta handling, manual render loop.
- Useful template for appsink-based compositing where app drives final draw.

**Risks**
- Queue/backpressure policy is heuristic (`length > 3`) and may increase latency or drop freshness unpredictably.
- Complex lifecycle/state sharing across threads; potential for subtle deadlocks/races if modified.
- GL resource deletion/context activation order is delicate.
- Error handling is partial in some paths (early returns may skip cleanup).

**Study Notes**
- Key learning artifact for `GstGLSyncMeta` usage and `GST_MESSAGE_NEED_CONTEXT` negotiation.
- Contrasts with sink-callback approach in `sdlshare2.c`; this file is more explicit/manual and modern GL (VAO/VBO/shaders).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/sdl/sdlshare2.c`

**Purpose**
- Alternative SDL+GStreamer GL sharing example using `glimagesink` `client-draw` callback, with app-side rendering in SDL context.

**Important Symbols / Configuration**
- Pipeline:
  - `videotestsrc ! video/x-raw,width=320,height=240,framerate=30/1 ! glimagesink name=glimagesink0`.
- GL setup:
  - Requests SDL GL 2.0 context.
  - Uses fixed-function OpenGL (`glBegin/glEnd`, matrix stack, immediate mode).
- Context sharing:
  - Wrapped SDL context via `gst_gl_context_new_wrapped(..., GST_GL_API_OPENGL)`.
  - `sync_bus_call()` provides display/app contexts on `NEED_CONTEXT`.
- Draw flow:
  - `on_client_draw()` maps sample to `GstVideoFrame` with `GST_MAP_GL`.
  - Schedules `executeCallback()` on main loop (`g_idle_add_full`) to draw in SDL thread/context.
  - Uses `GMutex`/`GCond` (`app_lock`, `app_cond`) to block until frame rendered.
- Event/quit handling:
  - `update_sdl_scene()` polls SDL events.
  - `stop_pipeline()` sets quit flag and sends EOS.

**Dependencies**
- Same core stack: SDL2, OpenGL(+GLX/X11 or WGL), GStreamer + gst-gl.
- Relies on `glimagesink` supporting `client-draw` signal.

**Integration Role**
- Demonstrates sink-driven integration model (GStreamer invokes client draw) versus appsink pull model.
- Shows main-loop-friendly synchronization approach for rendering callbacks.

**Risks**
- Per-frame `gst_video_info_from_caps()` (commented FIXME) is inefficient.
- Blocking wait in `on_client_draw()` can stall pipeline if UI/render thread is delayed.
- Fixed-function OpenGL path is legacy and less portable to core-profile-only environments.
- Similar cleanup caveat: context/object teardown must stay ordered.

**Study Notes**
- Good reference for `glimagesink` `client-draw` extension and thread handoff to UI loop.
- Useful comparison point with `sdlshare.c`: less manual GL resource setup, but tighter runtime coupling via condition waits.

