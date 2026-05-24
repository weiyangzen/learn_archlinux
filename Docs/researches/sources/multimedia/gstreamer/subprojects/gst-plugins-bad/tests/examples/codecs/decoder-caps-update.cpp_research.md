# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecs/decoder-caps-update.cpp

Source group: `group-024650-f169094837e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [decoder-caps-update.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecs/decoder-caps-update.cpp)
- **Purpose:** Interactive GStreamer test app to verify decoder behavior when upstream caps are changed at runtime via `capssetter` (PAR, FPS, optional HDR10 metadata).
- **Important symbols/config:**
  - Globals: `par`, `fps`, `set_hdr10`, `setter`, `updated`, `loop`, `input_lock`.
  - Input path: `keyboard_cb()` handles arrows (`KB_ARROW_*`) and keys (`k/q/m`), mutates caps on `setter`.
  - Observability: `decoder_caps_notify()` prints decoder `src` pad caps on `notify::caps`.
  - Runtime options: `--decoder` (required), `--encoder` or `--location` (one required), optional `--videosink`.
- **Dependencies:**
  - GStreamer core/video APIs (`gst`, `gstbase`, `gstvideo`), GLib main loop/options.
  - Local test helper `../key-handler.h` / `key-handler.c` for keyboard events.
- **Integration role:** Example/test under `gst-plugins-bad/tests/examples/codecs`; constructs dynamic pipeline with `parsebin ! capssetter name=setter ! <decoder> name=dec`, then watches bus + decoder caps changes while user updates negotiated caps.
- **Risks / caveats:**
  - `updated` is never reset to `FALSE`; once any update occurs, later unrelated keypresses still re-run caps set path.
  - HDR10 “toggle off” does not explicitly remove HDR fields from caps; disabling may not fully revert metadata.
  - `sink_name` is allocated by option parsing but never `g_free`’d (small leak in test app).
  - Pipeline description concatenates raw user strings; malformed values can break parse.
- **Study notes:**
  - Good reference for live caps mutation pattern: `gst_pad_get_current_caps` → `gst_caps_make_writable` → `gst_caps_set_simple` → `g_object_set(capssetter,"caps",...)`.
  - Demonstrates decoder-side verification via pad property notifications, not just bus messages.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecs/meson.build)
- **Purpose:** Build definition for the example binary `decoder-caps-update`.
- **Important symbols/config:**
  - Platform gate: only builds on `windows` and `linux`; otherwise `subdir_done()`.
  - Target sources: `decoder-caps-update.cpp` + shared `../key-handler.c`.
  - Build flags: `include_directories: [configinc]`, `c_args: gst_plugins_bad_args`, `install: false`.
- **Dependencies:** Links against `gst_dep`, `gstbase_dep`, `gstvideo_dep`.
- **Integration role:** Registers this example as a non-installed test/example executable within gst-plugins-bad’s Meson tree.
- **Risks / caveats:**
  - Example is excluded on non-Windows/Linux hosts, so behavior coverage is limited there.
  - Uses common project args/deps; changes in those shared variables can alter example behavior/buildability.
- **Study notes:** Minimal Meson pattern for test utilities that need shared helper C code and standard GStreamer dependency bundles.

