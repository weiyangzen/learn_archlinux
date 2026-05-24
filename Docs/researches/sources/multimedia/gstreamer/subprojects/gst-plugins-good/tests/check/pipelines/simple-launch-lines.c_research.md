# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/simple-launch-lines.c

Source group: `group-025070-c8a576ed87f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/av1c-qtmux-qtdemux.c`
- **Purpose:** Validates AV1 `av1C` codec configuration handling through `qtdemux` alone and `qtdemux -> qtmux -> qtdemux` round-trips.
- **Important symbols/config:** `codec_data_buffers_equal()`, `get_codec_data_size_for_path()`, `count_distinct_codec_data_for_path()`, `remux_av1_file()`. Assertions focus on minimal `codec_data` size (`4`), extended OBU presence (`>4`), and dual-entry persistence (`count == 2`).
- **Dependencies:** `filesrc`, `qtdemux`, `qtmux`, `appsink`, `filesink`, `GST_TEST_FILES_PATH`, temp-file APIs (`g_file_open_tmp`, `g_unlink`).
- **Integration role:** Guards MP4 AV1 extradata behavior at mux/demux boundaries, especially caps `codec_data` semantics.
- **Risks:** Hardcodes `d.video_0`; no full bit-exact validation of remuxed payloads (only size/distinct-count semantics for codec_data); finite bus wait (`10s`) can be environment-sensitive.
- **Study notes:** Strong pattern for caps-level regression checks; similar helper structure appears again in VPx container tests.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/effectv.c`
- **Purpose:** Smoke-tests all EffectTV-style video filters in simple pipelines.
- **Important symbols/config:** `run_test()` plus `CREATE_TEST(element)` macro generates 12 tests (`agingtv` … `warptv`); bus callback asserts no warning/error and requires EOS.
- **Dependencies:** `videotestsrc num-buffers=100`, `videoconvert`, each effect element, `fakesink`, GLib main loop + bus signal watch.
- **Integration role:** Broad plugin health check ensuring each effect element can preroll/play and terminate cleanly.
- **Risks:** Any warning is fatal (`g_assert_not_reached()`), so non-critical warnings become hard failures; no per-element skip logic for missing plugins.
- **Study notes:** Good macro-driven coverage style for large families of similarly tested elements.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/flacdec.c`
- **Purpose:** Verifies FLAC decode correctness and seek behavior using a known fixture.
- **Important symbols/config:** `_get_first_sample()` validates decoded caps (`16-bit`, `44.1kHz`, mono) and reads first PCM sample; tests cover full decode, full-range seek, partial seek.
- **Dependencies:** `filesrc ! flacparse ! flacdec ! appsink`, `GST_TEST_FILES_PATH/audiotestsrc.flac`, `gst_audio_info_from_caps`.
- **Integration role:** Regression coverage for decode output format and sample-domain seeking.
- **Risks:** Partial-seek assertion allows two sizes (`2048` or `2050`) due to clipping/rounding, indicating tolerated non-determinism; relies on fixture-specific expected sample value `0x066a`.
- **Study notes:** Demonstrates practical caps+payload verification, not just EOS success.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/isomp4-vpcc.c`
- **Purpose:** Validates VP8/VP9 `vpcc` metadata round-trip through ISO BMFF (`qtmux/qtdemux`) into caps.
- **Important symbols/config:** `require_elements_or_skip()` with strict mode via `GST_REQUIRE_TEST_ELEMENTS`; `run_demux_and_get_caps()` with dynamic pad linking; checks `profile`, `level`, bit-depths, chroma fields, and parsed `colorimetry`.
- **Dependencies:** `vp9enc`/`vp8enc`, `capssetter`, `qtmux`, `qtdemux`, `appsink`, `gst_video_colorimetry_from_string`, temp dir/file lifecycle.
- **Integration role:** Ensures container signaling maps back to decoder-facing caps consistently for VPx in MP4.
- **Risks:** Samples only first pulled sample/caps; assumes demuxed stream is the intended one; cleanup failures are not deeply inspected.
- **Study notes:** Useful strict-vs-skip element policy pattern for CI heterogeneity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/lame.c`
- **Purpose:** Basic encoder pipeline checks for `lamemp3enc` (or macro-substituted encoder).
- **Important symbols/config:** `ENCODER` macro, `test_format` (fixed `rate=22050`, `bitrate=24`), `test_caps_proxy` (input `48kHz` + resample + constrained output caps set).
- **Dependencies:** `gst_parse_launch`, `gstbufferstraw` helper API, `audiotestsrc`, `audioresample`, `fakesink`.
- **Integration role:** Verifies parse/negotiation and that encoded buffers are actually produced under expected caps constraints.
- **Risks:** No semantic audio validation; success is mostly “pipeline runs and emits buffer.”
- **Study notes:** File is intentionally reusable via `ENCODER` macro inclusion (see `twolame.c`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/simple-launch-lines.c`
- **Purpose:** Large smoke-test set for parse-launch pipeline strings across RTP pay/depay pairs, encoder/decoder pairs, and videomixer.
- **Important symbols/config:** `setup_pipeline()`, `run_pipeline()` bus poll loop, `test_rtp_payloaders`, `test_video_encoders_decoders`, `test_videomixer`. Includes special `appsrc` J2K data path (`gradient.j2k`).
- **Dependencies:** Many plugins (`rtp*pay/depay`, `jpeg/png/smoke`, `videomixer`, etc.), `GST_TEST_FILES_PATH`.
- **Integration role:** Broad integration sentinel for negotiation and basic runtime viability of many “good” elements.
- **Risks:** Very shallow correctness checks; timeout/poll logic is fragile and historically flaky (comment notes rare videomixer failure); broad plugin surface may produce environment-dependent failures.
- **Study notes:** Valuable as compatibility matrix, less valuable for deep behavior validation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/tagschecking.c`
- **Purpose:** Tests metadata tag round-trip through MP4-family mux/demux pipelines.
- **Important symbols/config:** Global `received_tags`; `bus_handler()` merges multiple TAG messages; `test_mux_tags()` sets tags via `GstTagSetter`; `test_demux_tags()` validates recovered tag names/values against sent list.
- **Dependencies:** `qtmux`, `mp4mux`, `3gppmux`, `qtdemux`, `fakesrc/filesrc/filesink/fakesink`, temporary files/dirs, taglist parsing from strings.
- **Integration role:** Ensures container metadata serialization/deserialization compatibility for common, geo, and user-rating tags.
- **Risks:** Uses global mutable tag state; multivalue-tag comparison loop appears to stop early per tag entry (limited depth of validation); relies on qtdemux minimum version gate.
- **Study notes:** Good example of mux+demux verification with actual tag-value comparisons instead of presence-only checks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/twolame.c`
- **Purpose:** Reuses `lame.c` tests for MP2 encoder by redefining `ENCODER` as `twolamemp2enc`.
- **Important symbols/config:** `#define ENCODER "twolamemp2enc"` then `#include "lame.c"`.
- **Dependencies:** Same as `lame.c`, but plugin target is `twolamemp2enc`.
- **Integration role:** Keeps equivalent pipeline/caps checks aligned across related audio encoders with minimal duplicated code.
- **Risks:** Inherited limitations from `lame.c` (buffer-existence checks, no payload semantics).
- **Study notes:** Classic compile-time test templating pattern in C test suites.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/vp9-codecprivate.c`
- **Purpose:** Verifies VP9 codec-private signaling round-trip in Matroska/WebM containers.
- **Important symbols/config:** Same skip/availability helpers as `isomp4-vpcc.c`; `test_mux_demux_vp9_codecprivate_roundtrip(muxer,file_ext)` asserts VP9 caps fields (`profile`, `level`, bit-depth/chroma).
- **Dependencies:** `vp9enc`, `capssetter`, `matroskamux`/`webmmux`, `matroskademux`, `appsink`.
- **Integration role:** Protects codec private metadata fidelity across mux/demux for Matroska-family formats.
- **Risks:** First-sample caps assumption; no colorimetry checks (unlike ISO MP4 VPCC test).
- **Study notes:** Near-duplicate test harness with container-specific demux/mux swap; candidate for shared helper extraction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/wavenc.c`
- **Purpose:** Validates `wavenc` pipeline operation with explicit stereo channel positions.
- **Important symbols/config:** `make_n_channel_wav(channels, arr)` builds manual graph (`audiotestsrc[] -> interleave(channel-positions) -> [identity|audioconvert] -> wavenc -> fakesink`); active test is `test_encode_stereo`.
- **Dependencies:** `interleave`, `wavenc`, `audiotestsrc`, `audioconvert/identity`, deprecated `GValueArray` (`GLIB_DISABLE_DEPRECATION_WARNINGS` used).
- **Integration role:** Checks that wavenc handles interleaved multichannel-style setup and reaches EOS without bus errors.
- **Risks:** Deprecated API usage; no output file/header/content verification; disabled multichannel test indicates incomplete coverage.
- **Study notes:** Primarily a pipeline-liveness test, not a RIFF/WAV conformance test.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/pipelines/wavpack.c`
- **Purpose:** End-to-end lossless round-trip test for `wavpackenc` + `wavpackdec`.
- **Important symbols/config:** `identity_handoff()` captures source buffers; `fakesink_handoff()` captures decoded buffers while ignoring known duplicate offset-0 rewrite; adapter-based byte aggregation and final `memcmp`.
- **Dependencies:** `audiotestsrc`, `identity`, `wavpackenc`, `wavpackdec`, `fakesink`, `GstAdapter`, bus watch for EOS/error and imperfect timestamp/offset element messages.
- **Integration role:** Strong integrity regression test: not only pipeline success, but byte-for-byte payload equality and timestamp/offset sanity checks.
- **Risks:** Relies on global `had_first_buffer` and a decoder-specific duplicate-buffer behavior assumption.
- **Study notes:** One of the more substantive tests here; useful template for codec losslessness validation.

