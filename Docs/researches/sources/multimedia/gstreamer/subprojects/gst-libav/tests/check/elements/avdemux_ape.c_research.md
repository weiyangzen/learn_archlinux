# Research: sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdemux_ape.c

Source group: `group-024212-62f1bd60c3ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avaudenc.c`
- **Purpose:** Harness-based regression tests for libav audio encoders, mainly EOS/drain behavior, high-channel-count stability, and input-memory alignment handling.
- **Important symbols/config:**
  - `test_audioenc_drain`: uses `avenc_aac`, pushes 2 buffers, sends EOS, starts new stream (`stream-start` + `segment`), pushes another buffer, drains outputs, asserts `num_output >= 3`.
  - `test_audioenc_16_channels`: regression for historical >8 channel crash/double-free path; uses 16-channel mask `0x3137D37`.
  - `test_audioenc_alignment_fixup`: uses `avenc_ac3`; intentionally varies float buffer alignment across 16 offsets for 100 pushes; fixed `N_SAMPLES=1536` to match AC-3 frame size.
- **Dependencies:** `gst/check/gstharness.h`, `gst/audio/audio.h`, encoder elements `avenc_aac`/`avenc_ac3`, core timing helpers (`gst_util_uint64_scale*`), segment/event APIs.
- **Integration role:** Guards `gst-libav` encoder wrapper behavior across stream restarts and memory-layout edge cases before handing data to FFmpeg internals.
- **Risks/fragility:**
  - Drain assertions can be codec/latency sensitive (`>=3` is intentionally loose in one test).
  - Alignment test assumes encoder baseclass won’t re-chunk when frame-sized input is respected.
  - Uses specific encoder availability; environment/plugin differences can break test setup.
- **Study notes:** Good reference for event sequencing around encoder drain/restart and for crafting misalignment stress tests with wrapped memory.

### `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdec_adpcm.c`
- **Purpose:** End-to-end pipeline test ensuring low-sample-rate ADPCM WAV decoding succeeds in both pull-like and push-like upstream behavior.
- **Important symbols/config:**
  - `decode_file(file, push_mode)`: builds `filesrc -> (identity|queue) -> decodebin -> fakesink`, waits for EOS.
  - `pad_added_cb`: links dynamic `decodebin` output to `fakesink`.
  - `error_cb`: bus sync handler that aborts via `g_error` on any error message.
  - `test_low_sample_rate_adpcm`: checks `wavparse` and `decodebin` registry presence, tests `591809.wav`.
  - Suite uses `tcase_skip_broken_test(...)`.
- **Dependencies:** GStreamer core/check framework, test media via `GST_TEST_FILES_PATH`, `wavparse`, `decodebin`, `filesrc`, `fakesink`, `queue`, `identity`.
- **Integration role:** Verifies libav ADPCM decode path works within normal decodebin-based playback topologies and both scheduling modes.
- **Risks/fragility:**
  - Hard dependency on external test file and plugin registry contents.
  - Sync bus handler with `g_error` is intentionally abrupt; failures terminate immediately.
  - Marked as broken/skipped in suite, so coverage may be absent in regular runs.
- **Study notes:** Useful pattern for dual-mode (push/pull) decode validation and dynamic-pad linking tests.

### `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdemux_ape.c`
- **Purpose:** Validates tag propagation/caching behavior when decoding APE, specifically that demuxer-emitted tags reach downstream.
- **Important symbols/config:**
  - `read_tags_from_file`: pipeline `filesrc -> decodebin -> fakesink`; installs sink pad probe for downstream events.
  - `event_probe`: captures first `GST_EVENT_TAG` into copied `GstTagList`.
  - `check_for_apedemux_tags`: asserts artist is `"Marvin Gaye"` and `GST_TAG_CONTAINER_FORMAT` exists.
  - `test_tag_caching`: requires `apedemux` and `decodebin`, tests `586957.ape`.
  - Comment notes `push_mode` parameter currently unused.
- **Dependencies:** GStreamer check/core, tag APIs, pad probes, test file path macro, `apedemux`/`decodebin`.
- **Integration role:** Protects metadata forwarding semantics across libav demux/decode stack integration, not just raw decode success.
- **Risks/fragility:**
  - Exact metadata expectation tied to fixture contents.
  - Only first tag event is captured; later tag updates are ignored.
  - `push_mode` dead parameter suggests incomplete variant coverage.
- **Study notes:** Clear example of using pad probes in tests to validate event-level metadata, not only buffers/messages.

### `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avvidenc.c`
- **Purpose:** Harness regression test for video encoder drain/restart correctness on `avenc_mjpeg`.
- **Important symbols/config:**
  - `test_videoenc_drain`: pushes two I420 64x64 frames, EOS drains encoder, starts new stream+segment at running time `2s`, pushes third frame, final EOS, expects exactly 3 outputs.
  - Uses explicit caps: `video/x-raw,format=I420,width=64,height=64`.
- **Dependencies:** `gst/check/gstharness.h`, `gst/video/video.h`, encoder element `avenc_mjpeg`, segment/event APIs.
- **Integration role:** Verifies libav video encoder wrapper handles stream boundary transitions and does not lose/duplicate frames across drain cycles.
- **Risks/fragility:**
  - Exact output count (`==3`) is stricter than audio test; sensitive if encoder behavior/latency model changes.
  - Assumes deterministic one-output-per-input behavior for selected codec/settings.
- **Study notes:** Compact template for encoder lifecycle tests with harness, including EOS-driven flushing and new-stream reinitialization.

