# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/opencv/gstmotioncells_dynamic_test.c

Source group: `group-024664-f909a0ad9886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/opencv/gstfacedetect_test.c`
- **Purpose:** Demo app for `facedetect` plugin; uses webcam face metadata to control a separate `playbin` media playback session.
- **Important symbols/configuration:** Global elements `playbin` (media player) and `pipeline` (`v4l2src -> videoscale -> videoconvert -> facedetect -> videoconvert -> autovideosink`), CLI flags `--control-volume` and `--silent`, fixed capture caps `RGB 320x240 @30fps`.
- **Message contract:** `bus_sync_handler()` filters `GST_MESSAGE_ELEMENT` with structure name `facedetect`, inspects `faces` list, and optionally checks fields like `mouth->x/y` and `nose->x/y` on first face structure.
- **Behavior:** If no faces detected, pauses `playbin`; if faces detected, resumes playbin; with `--control-volume`, hides mouth lowers volume and hides nose raises volume.
- **Dependencies:** GStreamer core (`gst/gst.h`), elements from base/good/bad plugin sets (`playbin`, `v4l2src`, `facedetect`, converters/scaler, sink), GLib option parsing.
- **Integration role:** Test/example under `gst-plugins-bad` showing how OpenCV-based detection metadata on the bus can drive external application logic.
- **Risks/limitations:** Hardcoded `v4l2src` and caps reduce portability; no EOS/error bus handling in main loop; volume logic uses coarse ±0.5 steps and wide `[0,10]` range; only first detected face is used for feature-field checks.
- **Study notes:** Good reference for consuming custom element messages and mapping metadata to non-graph control (`playbin` state/property changes).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/opencv/gsthanddetect_test.c`
- **Purpose:** Demo app for `handdetect` plugin; maps recognized gestures to media controls (pause/playback seek/volume).
- **Important symbols/configuration:** Same two-graph pattern (`pipeline` for camera+detect, `playbin` for file playback), fixed caps `RGB 320x240 @30fps`, sink is `xvimagesink`.
- **Message contract:** `bus_sync_handler()` filters `hand-gesture` element messages and checks `"gesture"` string values (`"palm"`, `"fist"`), plus `x`/`y` numeric fields.
- **Behavior:** `"palm"` pauses playback; `"fist"` prints fields, sets volume from Y (`10 - y/24`), computes seek position from X (`length * x / 320`), seeks and resumes.
- **Dependencies:** GStreamer core/base plus `handdetect` plugin and X video sink availability.
- **Integration role:** Example of gesture-driven control path and bus-message parsing pattern for OpenCV plugin outputs.
- **Risks/limitations:** Assumes message fields always exist and types match; hardcoded frame width (`320`) tied to caps; no runtime bounds checks on computed volume/seek inputs beyond formula; no general bus error/EOS handling.
- **Study notes:** Useful for understanding event-style control (gesture metadata -> property/state/seek operations) and duration-based seek mapping.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/opencv/gstmotioncells_dynamic_test.c`
- **Purpose:** Interactive runtime test for `motioncells` element properties, emphasizing dynamic property tuning while pipeline is running.
- **Important symbols/configuration:** `print_element_properties()` introspects writable non-construct-only properties and prints current values/types; pipeline `source -> videorate -> capsfilter(framerate=10/1) -> videoconvert -> motioncells -> videoconvert -> autovideosink`.
- **Runtime interface:** Source mode selected by argv (`test` uses `videotestsrc pattern=ball`, default/`v4l*` uses `v4l2src`); stdin loop accepts `property=value` or `q/quit`; applies via `gst_util_set_object_arg()`.
- **Dependencies:** GStreamer core utilities/reflection APIs, `motioncells` plugin, standard video elements.
- **Integration role:** Developer-facing diagnostic/example tool for rapid manual experimentation with `motioncells` parameters without recompilation.
- **Risks/limitations:** No validation feedback on invalid property names/values beyond GObject behavior; limited CLI UX; no explicit bus watch for pipeline errors; camera source default may fail on systems without V4L2.
- **Study notes:** Strong reference for GObject property introspection/filtering and live element retuning patterns in GStreamer.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/opencv/meson.build`
- **Purpose:** Build definitions for the three OpenCV example test executables.
- **Important symbols/configuration:** `examples` array includes `gstmotioncells_dynamic_test`, `gsthanddetect_test`, `gstfacedetect_test`; loop derives `src_file = <name>.c`; all built with `gst_dep`, `gstbase_dep`, `configinc`, and `gst_plugins_bad_args`; `install: false`.
- **Dependencies:** Requires GStreamer development deps exposed as Meson variables in parent build.
- **Integration role:** Keeps these as non-installed test/example binaries within `gst-plugins-bad` test tree.
- **Risks/limitations:** Build only checks declared deps, not runtime plugin/device availability; examples may compile but fail at runtime if specific elements (`facedetect`, `handdetect`, `motioncells`, camera sinks/sources) are missing.
- **Study notes:** Minimal Meson pattern for batch-building similarly structured example programs.

