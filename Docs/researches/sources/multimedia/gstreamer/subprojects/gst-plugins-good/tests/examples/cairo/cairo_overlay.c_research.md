# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/cairo/cairo_overlay.c

Source group: `group-025073-b025fcd2ae52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/cairo/cairo_overlay.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/cairo/cairo_overlay.c)

- **Purpose:** Minimal GStreamer example showing how to use `cairooverlay` to draw per-frame Cairo graphics on a video stream.
- **Important symbols/config:**
- `on_message(...)`: bus message handler; quits loop on `ERROR`, `WARNING`, and `EOS`.
- `CairoOverlayState`: shared state between `caps-changed` and `draw`; stores `valid` + `GstVideoInfo`.
- `prepare_overlay(...)`: updates `GstVideoInfo` from negotiated caps.
- `draw_overlay(...)`: draws an animated heart; animation scale depends on `timestamp`.
- `setup_gst_pipeline(...)`: builds `videotestsrc ! videoconvert ! cairooverlay ! videoconvert ! ximagesink|autovideosink`, wires `draw` and `caps-changed` signals.
- `main(...)`: initializes GStreamer/GLib loop, runs pipeline, tears down.
- **Dependencies used in code:** GLib main loop/signals, GStreamer core/video APIs, Cairo drawing API, `cairooverlay` plugin element, video sinks (`ximagesink` with fallback to `autovideosink`).
- **Integration role:** Example app under `tests/examples`; demonstrates runtime signal integration and required format conversion around `cairooverlay` (ARGB handling via `videoconvert`).
- **Risks/limitations:**
- Quits on `WARNING`, which is unusual for production behavior.
- Only asserts `cairo_overlay` creation; other element creation failures are not checked before `gst_bin_add_many`.
- Commented FIXME: assumes pixel aspect ratio `1/1`; overlay shape can distort otherwise.
- `GMainLoop` is not explicitly unreffed (minor cleanup issue in sample code).
- **Study notes:**
- Key pattern is “cache negotiated caps in `caps-changed`, use cached dimensions in `draw`”.
- Good reference for connecting custom rendering logic into a live pipeline without writing a full plugin.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/cairo/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/cairo/meson.build)

- **Purpose:** Build definition for the `cairo_overlay` example binary.
- **Important symbols/config:**
- Guarded by `if cairo_dep.found()`: example is optional and only built when Cairo is available.
- `executable('cairo_overlay', 'cairo_overlay.c', ...)` with `install: false` (test/example artifact, not installed system-wide).
- Uses `c_args : gst_plugins_good_args` and `include_directories : [configinc]` to inherit project-wide plugin-good build settings.
- **Dependencies declared:** `gstvideo_dep`, `gst_dep`, `cairo_dep`, `libm`.
- **Integration role:** Hooks this example into the gst-plugins-good Meson build graph while keeping it non-installing and dependency-conditional.
- **Risks/limitations:**
- If Cairo is missing, this target silently disappears from build output (expected, but easy to overlook).
- `libm` is linked explicitly; if toolchain/platform handles math libs differently, this is a portability consideration to verify.
- **Study notes:**
- Useful Meson pattern for optional examples: dependency guard + non-installed executable target.

