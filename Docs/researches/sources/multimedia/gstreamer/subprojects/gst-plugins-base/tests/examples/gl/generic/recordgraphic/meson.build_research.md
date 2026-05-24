# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/recordgraphic/meson.build

Source group: `group-024862-7b92722b2e60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/recordgraphic/main.cpp`

**Purpose**
- Example app that builds a GStreamer GL pipeline, applies custom OpenGL drawing via `glfilterapp` (`client-draw`), then encodes/muxes to `record.avi`.
- Demonstrates GPU path: `videotestsrc -> glupload -> glfilterapp -> glcolorconvert -> gldownload -> avenc_mpeg4 -> avimux -> filesink`.

**Important symbols/configuration**
- `bus_call(...)`: handles `EOS` and `ERROR` messages; exits `GMainLoop`.
- `drawCallback(...)`: fixed-function OpenGL rendering of a rotating textured cube; returns `TRUE` to signal texture handled.
- `g_setenv("GST_GL_API", "opengl", FALSE)`: forces desktop OpenGL (explicitly not GL3/GLES2-capable example).
- Caps:
  - input caps on `videotestsrc -> glupload`: `video/x-raw`, `320x240`, `25/1`.
  - output caps on `gldownload -> avenc_mpeg4`: `video/x-raw`, `640x480`.
- Runtime params:
  - `videotestsrc num-buffers=400`
  - `filesink location=record.avi`

**Dependencies**
- GStreamer core/video/GL (`gst/gst.h`, `gst/video/video.h`, `gst/gl/gstglfuncs.h`).
- GLib main loop and bus watch infrastructure.
- OpenGL fixed-function API (`glBegin/glEnd`, matrix stack, `GL_TEXTURE_2D`).
- Plugin availability required at runtime: `glupload`, `glfilterapp`, `glcolorconvert`, `gldownload`, `avenc_mpeg4`, `avimux`, `filesink`, `videotestsrc`.

**Integration role**
- Test/example coverage for GL filter app callback integration plus round-trip GPU upload/download and file recording.
- Useful as a reference for custom draw callback wiring (`g_signal_connect(..., "client-draw", ...)`).

**Risks / issues**
- `bus` is unreffed after `gst_bus_add_watch`, but later reused in startup-error path via `gst_bus_poll(bus, ...)`; this is a use-after-unref bug risk.
- Fixed-function OpenGL is legacy and not portable to modern GLES-only/GL3-only environments.
- Error messages include copy-paste text mismatches (some warnings name wrong link pair), reducing diagnosability.
- Hardcoded codec/container/output path (`avenc_mpeg4`, AVI, `record.avi`) can fail depending on installed codec set and permissions.

**Study notes**
- Compare this callback style with newer GL filter APIs and shader-based (`gl3/gles2`) examples.
- Confirm bus lifetime pattern in other examples (either keep bus ref until teardown, or reacquire from pipeline when polling).
- For portability, study how `gstgl` negotiates contexts when `GST_GL_API` is not forced.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/generic/recordgraphic/meson.build`

**Purpose**
- Build definition for the `recordgraphic` example binary.

**Important symbols/configuration**
- Guarded by `if have_cxx`: only builds when C++ compiler/toolchain is available.
- `executable('recordgraphic', 'main.cpp', ...)` with `install: false` (test/example artifact, not installed system-wide).
- Links against `gstgl_dep` and `gstglproto_dep`.

**Dependencies**
- Meson variables from surrounding project context: `have_cxx`, `gstgl_dep`, `gstglproto_dep`.

**Integration role**
- Registers this example into the gst-plugins-base examples build graph under GL/generic tests.

**Risks / issues**
- No fallback/stub when `have_cxx` is false; target silently absent.
- Build success depends on GL and protocol deps being configured by upper-level Meson files.

**Study notes**
- Check sibling example `meson.build` files to see whether extra deps (e.g., video/base) are implicitly provided by `gstgl_dep` or added explicitly elsewhere.

