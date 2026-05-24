# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/overlaycomposition/overlaycomposition.c

Source group: `group-024876-b111547576d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/overlaycomposition/meson.build`

**Purpose**
- Defines a non-installed example test executable `overlaycomposition` built from `overlaycomposition.c`.

**Important symbols/configuration**
- `executable('overlaycomposition', 'overlaycomposition.c', ...)`
- `dependencies: [video_dep, gst_dep, gio_dep, libm]`
- `c_args : gst_plugins_base_args`
- `include_directories : [configinc]`
- `install: false` confirms this is for test/examples, not deployment.

**Dependencies**
- GStreamer core/video (`gst_dep`, `video_dep`)
- GLib/GIO (`gio_dep`)
- math library (`libm`) for `sin`/`sqrt`.

**Integration role**
- Build-system hook that makes the sample available in the gst-plugins-base test/examples tree, useful for validating `overlaycomposition` behavior during development.

**Risks**
- If `overlaycomposition` plugin or dependent features are not built in the environment, runtime creation of elements will fail even though compile/link succeeds.

**Study notes**
- This file is minimal and delegates most behavior to shared project vars (`gst_plugins_base_args`, `configinc`, dep objects), so understanding parent Meson files is key for full build context.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/overlaycomposition/overlaycomposition.c`

**Purpose**
- Demonstrates dynamic video overlay composition in a GStreamer pipeline by drawing a moving RGBA logo over a `videotestsrc` stream using the `overlaycomposition` element’s `draw` callback.

**Important symbols/configuration**
- Constants: `VIDEO_WIDTH 720`, `VIDEO_HEIGHT 480`, `VIDEO_FPS 50`.
- Global state: `logo_buf`, `main_loop`, `count`.
- `create_overlay_buffer()`: decodes base64+gzip pixbuf payload into a `GstBuffer` and attaches `GstVideoMeta` with `GST_VIDEO_OVERLAY_COMPOSITION_FORMAT_RGB`.
- `OverlayState { gboolean valid; GstVideoInfo info; }` with `prepare_overlay()` wired to `"caps-changed"`.
- `calculate_position()`: sinusoidal x/y motion (`SPEED_SCALE_FACTOR = VIDEO_FPS * 4`).
- `draw_overlay()`: builds `GstVideoOverlayRectangle` and returns `GstVideoOverlayComposition`.
- `main()`: pipeline `videotestsrc ! capsfilter ! overlaycomposition ! videoconvert ! <videosink>`; sink configurable via `--videosink`.

**Dependencies**
- GStreamer: pipeline, bus/messages, caps, overlay composition/video meta APIs.
- GLib/GIO: option parsing, main loop, zlib decompressor, base64 decode, memory/object utilities.
- `libm`: trig/math for overlay motion.

**Integration role**
- Example-level integration test of:
  - Overlay composition format negotiation (`GST_VIDEO_OVERLAY_COMPOSITION_BLEND_FORMATS` caps).
  - Draw-time composition callback path.
  - Runtime message/error handling and loop control.

**Risks**
- Fixed `64 * 1024` decompression buffer can break if embedded image grows.
- Multiple `g_assert` checks make malformed payloads fatal (debug-style behavior, not hardened runtime handling).
- `GST_MESSAGE_WARNING` path prints `"ERROR"` label (log clarity issue).
- `logo_buf` is global and never explicitly unreffed before exit (minor sample leak).
- `draw_overlay()` ignores `sample` content and depends on global `count`; behavior is demo-oriented, not per-frame metadata driven.

**Study notes**
- Good reference for implementing custom overlays via `overlaycomposition` signals.
- Caps setup with `GST_VIDEO_OVERLAY_COMPOSITION_BLEND_FORMATS` is central: it ensures formats compatible with blending.
- The moving-logo math is intentionally borrowed from `videotestsrc` pattern logic, useful for deterministic animation testing.

