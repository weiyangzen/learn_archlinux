# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/doublecube/meson.build

Source group: `group-024861-ec6fd5fa29a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/doublecube/main.cpp`

**Purpose**
- GStreamer GL example app that reads one video file and fans it out into three rendering branches:
  - `glimagesink0` with custom `client-draw` callback (textured rotating cube)
  - `glfiltercube -> glimagesink1` (built-in GL cube filter path)
  - direct `glimagesink2` (baseline display path)
- Also overlays estimated input video FPS via `textoverlay`.

**Important symbols / configuration**
- `bus_call`: handles `EOS`/`ERROR`, stops `GMainLoop`.
- `textoverlay_sink_pad_probe_cb`: pad probe on `textoverlay` sink; counts buffers per second and sets overlay text.
- `reshapeCallback`: sets viewport/projection on sink reshape.
- `drawCallback`: maps GL-backed video frame (`GST_MAP_GL`), extracts texture ID from `v_frame.data[0]`, renders immediate-mode textured cube, prints scene render FPS.
- `cb_new_pad`: dynamic `decodebin` pad handler; links only video pads to `videoconvert` sink once.
- Pipeline construction in `main`:
  - Source/decode: `filesrc -> decodebin`
  - Common path: `videoscale` (named `videoconvert0`) -> `textoverlay` -> `tee`
  - Branches: `tee->queue0->glimagesink0` (filtered caps 600x400), `tee->queue1->glfiltercube->glimagesink1`, `tee->queue2->glimagesink2`
- Runtime options:
  - Requires exactly one CLI arg (`videolocation`)
  - `filesrc num-buffers=1000`
  - `textoverlay font_desc="Ahafoni CLM Bold 30"`

**Dependencies**
- GStreamer core + GL stack: `<gst/gst.h>`, `<gst/gl/gl.h>`, `<gst/gl/gstglfuncs.h>`
- GStreamer video frame/caps APIs (`GstVideoInfo`, `GstVideoFrame`)
- OpenGL fixed-function calls (`glMatrixMode`, `glBegin`, etc.)
- GLib main loop/signals and bus watch.

**Integration role**
- Test/example under `gst-plugins-base/tests/examples/gl/generic`: demonstrates custom GL rendering callback interoperability with GL textures from pipeline buffers, alongside standard GL elements in the same graph.

**Risks / caveats**
- Uses legacy fixed-function OpenGL and immediate mode; portability to modern core-profile contexts may be limited.
- FPS probe assumes valid buffer timestamps and uses static mutable state (not thread-safe across multiple pads/instances).
- `gst_pad_get_current_caps(pad)` return is used without null-check.
- Variable naming mismatch (`videoscale` stored in `videoconvert`) may confuse maintenance.
- In `GST_STATE_CHANGE_FAILURE` block, code polls `bus` after it was unreffed earlier (lifetime bug in this sample path).

**Study notes**
- Good reference for:
  - Dynamic-pad linking (`decodebin`).
  - Tee-based multi-branch GL pipelines.
  - `client-draw` texture consumption path (`GST_MAP_GL` + texture ID extraction).
  - Attaching pad probes for live overlay metrics.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/doublecube/meson.build`

**Purpose**
- Minimal build rule for the `doublecube` example executable.

**Important symbols / configuration**
- Guarded by `if have_cxx`.
- `executable('doublecube', 'main.cpp', dependencies : [gstgl_dep, gstglproto_dep], install: false)`:
  - Builds only when C++ compiler is available.
  - Links against GStreamer GL and GL protocol deps.
  - Not installed system-wide (`install: false`), consistent with test/example usage.

**Dependencies**
- Meson variables expected from parent build context:
  - `have_cxx`
  - `gstgl_dep`
  - `gstglproto_dep`

**Integration role**
- Hooks this example into the gst-plugins-base examples/test build graph without making it a packaged runtime artifact.

**Risks / caveats**
- Hard dependency on GL-related Meson deps; build omitted/fails if GL stack isn’t configured.
- No extra platform conditionals here; assumes parent config resolves platform GL differences.

**Study notes**
- Shows canonical pattern in this tree for optional C++ example binaries tied to GL feature availability.

