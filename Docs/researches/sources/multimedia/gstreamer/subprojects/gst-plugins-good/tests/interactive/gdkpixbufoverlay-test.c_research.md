# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/gdkpixbufoverlay-test.c

Source group: `group-025107-fbab71c9e091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/equalizer-test.c`
- **Purpose:** Interactive stress test for `equalizer-nbands` by sweeping per-band gain and all-band gain while audio plays via `playbin`.
- **Key symbols/config:** `check_bus()`, `equalizer_set_band_value*()`, `do_slider_fiddling()`, CLI `--audiosink`; gain sweep range `-24.0..12.0` with `0.5` step.
- **Dependencies:** GStreamer core (`playbin`, bus polling, child-proxy API), GLib option parsing; runtime plugins: `equalizer-nbands`, `audioconvert`, chosen sink.
- **Integration role:** Builds custom audio sink bin (`equalizer -> audioconvert -> sink`) and injects into `playbin` (`audio-sink` property) to validate live property changes under playback.
- **Risks:** Heavy use of `g_assert/g_error` (hard aborts), URI built as `file://%s` (no escaping), loop only exits on EOS/error, minimal cleanup paths on early failure.
- **Study notes:** Good reference for controlling equalizer bands through `GstChildProxy` children (`gain` on each band object).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/gdkpixbufoverlay-test.c`
- **Purpose:** Demonstrates animated watermark/logo overlay using `gdkpixbufoverlay`.
- **Key symbols/config:** Embedded `gzipped_pixdata_base64`; `create_overlay_pixbuf()` decompresses + validates pixbuf header; `buffer_cb()` updates `offset-x/y`; `calculate_position()` sinusoidal motion.
- **Dependencies:** `gio` (zlib decompressor), `gdk-pixbuf`, `gst/video`; runtime elements `videotestsrc`, `queue`, `gdkpixbufoverlay`, `capsfilter`, `ximagesink`.
- **Integration role:** Shows per-buffer property updates via sink-pad probe and composition-format caps (`GST_VIDEO_OVERLAY_COMPOSITION_BLEND_FORMATS`).
- **Risks:** Fixed 64 KiB decompression buffer + asserts, X11-specific sink, bus watch handles only errors (no EOS path).
- **Study notes:** Useful pattern for animated overlay without subclassing an element: pad probe + mutable element properties.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/gdkpixbufsink-test.c`
- **Purpose:** GTK interactive frame-preview/seeking tool using `gdkpixbufsink`.
- **Key symbols/config:** `AppInfo` state struct; dynamic `decodebin` hookup in `new_decoded_pad()`; `bus_message_cb()` handles `preroll-pixbuf`/`pixbuf`; slider + accurate-seek checkbox.
- **Dependencies:** GStreamer + GTK; runtime `filesrc`, `decodebin`, `videoconvert`, `videoscale`, `capsfilter`, `gdkpixbufsink`.
- **Integration role:** Connects media bus messages to GTK image updates, combining playback control with UI seeking behavior.
- **Risks:** `g_error()` abort paths; seek on every slider change can be noisy; resource teardown is minimal in GUI path (practical leak in test utility).
- **Study notes:** Clear example of consuming element messages carrying `GdkPixbuf` payloads and wiring to UI.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/meson.build`
- **Purpose:** Build manifest for interactive test binaries.
- **Key symbols/config:** `tests` array with optional dependency tuples; conditional inclusion on `gtk_dep`, `x11_dep`, `have_oss4`; `executable()` loop.
- **Dependencies:** Base deps always include `gst_dep`, `gstbase_dep`, `libm`; per-test extras like `gstvideo_dep`, `gstaudio_dep`, `gstapp_dep`, `gtk_dep`.
- **Integration role:** Central build gate controlling which interactive diagnostics are compiled on a platform.
- **Risks:** Feature-gated tests silently omitted when deps unavailable, reducing exercised coverage.
- **Study notes:** Dependency tuple pattern (`t.get(1, [])`) is reusable for compact Meson test matrices.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/test-accurate-seek.c`
- **Purpose:** Empirically measure sample-accurate seeking across encoded audio formats.
- **Key symbols/config:** Synthetic signal generator (`generate_test_data()`), sample↔time conversion helpers, `_memmem()` search, `test_seek_FORMAT_TIME_by_sample()`.
- **Dependencies:** `gst`, `gst/base` (`GstAdapter`), `gst/audio`, `gst/app`; runtime encoders/muxers (`wavenc`, `flacenc`, `vorbisenc+oggmux`, `lamemp3enc`).
- **Integration role:** End-to-end harness: generate deterministic source audio, encode file, decode via `appsink`, seek, and compare requested sample vs. PTS/data offset.
- **Risks:** Assert-driven failures, fixed output filenames in cwd, whole-file buffering into memory, plugin availability variance across systems.
- **Study notes:** Strong reference for building objective seek-accuracy checks using deterministic waveforms and byte-pattern matching.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/test-oss4.c`
- **Purpose:** Probe OSS4 source/sink element behavior and advertised caps.
- **Key symbols/config:** `probe_element()`, `probe_details()`, `probe_pad()`; CLI flag `--show-mixer-messages` exists but is not used in logic.
- **Dependencies:** GStreamer core; runtime `oss4sink`, `oss4src`.
- **Integration role:** Smoke/probing utility for OSS4 plugin presence, pad caps exposure, and safe `device-name` access when device path is invalid.
- **Risks:** Deprecated-API warning suppression; option/constant dead code (`opt_show_mixer_messages`, `WAIT_TIME`); hard assumptions via asserts.
- **Study notes:** Demonstrates safe pre-open property probing by forcing invalid `device` first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/test-segment-seeks.c`
- **Purpose:** Validate smooth playback using repeated 1-second segment seeks.
- **Key symbols/config:** `SEGMENT_DURATION`, `GST_SEEK_FLAG_SEGMENT | GST_SEEK_FLAG_ACCURATE` (+ initial `FLUSH`), bus waits for `ASYNC_DONE` and `SEGMENT_DONE`.
- **Dependencies:** GStreamer `playbin` + URI helpers.
- **Integration role:** Exercises segment-seek control flow and preroll transitions likely used by trick-play/editing scenarios.
- **Risks:** `g_assert` on bus errors (aborts), simplistic loop/control with minimal diagnostics, no graceful recovery.
- **Study notes:** Useful sequence for segmented playback orchestration: seek segment, preroll, play, wait segment-done, repeat.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/videobox-test.c`
- **Purpose:** Interactive stress test for `videobox` property updates over time.
- **Key symbols/config:** `make_pipeline()`, `MAX_ROUND`, per-round updates of `top/bottom/left/right` with oscillating direction.
- **Dependencies:** GStreamer parse-launch; runtime `videotestsrc`, `videobox`, `xvimagesink`.
- **Integration role:** Quick regression surface for runtime geometry changes and sink stability.
- **Risks:** X11/XVideo sink dependency, minimal error handling (polls only for error presence), single hardcoded pipeline type.
- **Study notes:** Compact example of periodic property mutation while playing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/videocrop-test.c`
- **Purpose:** Broader `videocrop` compatibility test across pad-template-derived caps while changing crop values live.
- **Key symbols/config:** `video_crop_get_test_caps()`, `test_with_caps()`, `OUT_WIDTH/OUT_HEIGHT`, `TIME_PER_TEST`, `FRAMERATE`; CLI `--videosink`, `--caps`, `--with-videoconvert`.
- **Dependencies:** GStreamer core; runtime `videotestsrc`, `capsfilter`, `videocrop`, `videoscale`, optional `videoconvert`, sink candidates.
- **Integration role:** Negotiation and runtime-behavior probe for `videocrop` across many formats and sink paths.
- **Risks:** Comments note potential negotiation race (pad blocking disabled), assert/error-heavy exits, minor code hygiene issues (e.g., `caps` object lifecycle in skip path).
- **Study notes:** Good template for iterating supported caps and running timed mutation loops with bus error checks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/videocrop2-test.c`
- **Purpose:** Simpler interactive `videocrop` animation test (single pipeline pattern).
- **Key symbols/config:** `MAX_ROUND`, oscillating positive crop bounds, `make_pipeline()` with `videotestsrc ! videocrop ! xvimagesink`.
- **Dependencies:** GStreamer parse-launch; runtime `videocrop`, `xvimagesink`.
- **Integration role:** Lightweight sanity check complementary to the more exhaustive `videocrop-test.c`.
- **Risks:** Platform sink dependency, sparse diagnostics, only one test type.
- **Study notes:** Minimal harness for reproducing dynamic crop behavior issues quickly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/interactive/ximagesrc-test.c`
- **Purpose:** Basic smoke test ensuring `ximagesrc` pipeline reaches PLAYING and runs briefly.
- **Key symbols/config:** Pipeline string `ximagesrc ! fakesink`; 5-second timeout via `g_timeout_add_seconds()` and `terminate_playback()`.
- **Dependencies:** GStreamer core + X11 capture plugin.
- **Integration role:** Fast runtime check for screen-capture source operability.
- **Risks:** No bus/error watch after startup, minimal cleanup (test utility style), X11 environment requirement.
- **Study notes:** Tiny reference for “run pipeline for fixed wall-clock duration” with a GLib main loop.

