# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/inference-utils.c

Source group: `group-024627-020bbb2583d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/hls_demux.c`
- **Purpose:** End-to-end unit tests for `hlsdemux` behavior via mocked HTTP source callbacks, covering basic playback, master/media playlist handling, seek semantics, and download failures.
- **Important symbols/config:** `TS_PACKET_LEN`, `generate_transport_stream()`, `setup_test_variables()`, `gst_hlsdemux_test_src_start/create`, network-failure injector `gst_hlsdemux_test_network_error_src_create`, and boilerplate macros for test case lifecycle.
- **Dependencies:** `gst/check/gstcheck.h`, `adaptive_demux_common.h`, adaptive demux test engine callbacks (`appsink_received_data`, `appsink_eos`, bus error callback).
- **Integration role:** Validates interaction between `hlsdemux` and adaptive demux test harness, including URI request ordering, segment re-fetch on seek, and error propagation on 404/network interruption.
- **Risks/study notes:** Relies on harness-specific behavior (e.g., retry count assumption in comments); includes workaround callback (`missing_message_eos_callback`) for missing error-message behavior, signaling known integration debt.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/hlsdemux_m3u8.c`
- **Purpose:** Parser-focused tests for HLS M3U8 logic (master/media playlists, variants, live updates, byte ranges, encryption tags, map tags, URI edge cases).
- **Important symbols/config:** Large static playlist fixtures, `load_playlist()`, `do_test_load_main_playlist_variant()`, `check_on_demand_playlist()`, and `test_map_tag()` for `EXT-X-MAP` reference-sharing behavior.
- **Dependencies:** Includes both `m3u8.h` and `m3u8.c` directly; uses `gst_hls_master_playlist_*` / `gst_m3u8_*` APIs and gst-check assertions.
- **Integration role:** Guards parser correctness independent of full demux pipeline; validates caps-relevant metadata like durations, sequence numbers, selected variants, and key/IV inheritance.
- **Risks/study notes:** Significant feature block under `#if 0` (alternate audio/subtitles/client simulation) means important scenarios are currently not compiled/tested.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/id3mux.c`
- **Purpose:** Round-trip tests for `id3mux` output correctness by feeding synthetic MP3 frames through `id3mux ! id3demux`.
- **Important symbols/config:** Tag generators/checkers keyed by bitmask (`test_taglib_id3mux_create_tags`, `test_taglib_id3mux_check_tags`), UTF encoding check helper, random-mask loop (`run_id3mux_test`) for combinational coverage.
- **Dependencies:** `gst/check`, core GStreamer tag APIs, presence of `id3demux` plugin feature.
- **Integration role:** Verifies both serialized ID3 payload correctness and demuxed semantic tags, with version-specific handling (v2.3 vs v2.4).
- **Risks/study notes:** Float tags (gain/peak) checked with tolerance; randomized masks improve coverage but can make failures less deterministic without fixed seed awareness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/inference-utils.c`
- **Purpose:** Shared helpers for inference-element tests: expected tensor fill routines, tensor value assertions, temporary model/modelinfo manipulation, and test video buffer generation.
- **Important symbols/config:** Macro-generated fill/assert functions, `assert_tensor_values_*`, `setup_model_with_modelinfo/ranges/without_input_info`, `cleanup_temp_model`, `create_solid_color_buffer*`, `create_solid_gray_buffer`.
- **Dependencies:** GLib/GIO file APIs, gst-check assertions, `gst/video`, `gst/analytics` tensor types.
- **Integration role:** Centralizes deterministic fixtures and validation utilities used by multiple inference tests, reducing duplicated test logic.
- **Risks/study notes:** Temp model setup touches filesystem state; failure paths mostly assert-hard, so partial artifacts can remain if a test aborts early.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/inference-utils.h`
- **Purpose:** Public header for inference test utilities.
- **Important symbols/config:** Declarations for RGB/gray expected-fillers, tensor assert helpers, temporary model setup/cleanup, and solid-color/gray buffer constructors.
- **Dependencies:** `glib.h`, `gst/video/video.h`, `gst/analytics/analytics.h`.
- **Integration role:** Defines reusable contract for inference test files to share common fixtures and strict tensor checks.
- **Risks/study notes:** Callers must pass correct `n_values` and data types; assert helpers enforce exact tensor type matching.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/interlace.c`
- **Purpose:** Harness tests for `interlace` element negotiation and passthrough/transform behavior.
- **Important symbols/config:** Tests around `field-pattern`, `top-field-first`, mixed/progressive/interleaved `interlace-mode`, and framerate compatibility checks.
- **Dependencies:** `gstharness`, `gst/video`, gst-check assertions.
- **Integration role:** Ensures caps negotiation and buffer acceptance/rejection (`GST_FLOW_OK` vs `GST_FLOW_NOT_NEGOTIATED`) are stable across key mode/framerate combinations.
- **Risks/study notes:** Focuses on negotiation/result codes, not deep content verification of produced fields.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/ioutracker.c`
- **Purpose:** Validates `ioutracker` track association/lifecycle over analytics metadata.
- **Important symbols/config:** `setup_ioutracker()`, `create_buffer()` adding `GstAnalyticsODMtd`, tests for no-overlap, overlap, lost-track threshold, and prediction catch-up.
- **Dependencies:** `gstharness`, `gst/analytics/analytics.h`.
- **Integration role:** Confirms tracker writes/updates `GstAnalyticsTrackingMtd` relations, keeps IDs stable under IOU match, and marks/removes lost tracks according to configured policy.
- **Risks/study notes:** Behavior heavily depends on element properties (`iou-score-threshold`, `min-frame-count-for-lost-track`); timestamp-driven assertions require stable PTS progression.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/jifmux.c`
- **Purpose:** Validates EXIF writing in `jifmux` from GStreamer tag metadata using libexif inspection.
- **Important symbols/config:** Extensive `tag_map` from GST tags to EXIF tags/types, many conversion helpers for enum-like tags, `generate_jif_file_with_tags*`, `libexif_check_tags*`.
- **Dependencies:** `libexif`, GStreamer tag system, runtime elements (`videotestsrc`, `jpegenc`, `jifmux`).
- **Integration role:** End-to-end check that tags injected into `jifmux` are persisted correctly in JPEG EXIF payload, including derived/fractional/geolocation fields.
- **Risks/study notes:** Single large test function exercises many cases; failures can be noisy and slower to localize. Environment dependency on plugins/libexif availability is significant.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/jpeg2000parse.c`
- **Purpose:** Parser tests for `jpeg2000parse` across raw codestream/container variants (`jpc`, `j2c`, `jp2`) and mono/RGB examples.
- **Important symbols/config:** Static pad templates for source/sink caps, embedded test bitstreams, parser harness globals (`ctx_*` from `parser.h`), `verify_buffer()` for size adjustment cases.
- **Dependencies:** `parser.h` shared parser test framework, `gstjpeg2000sampling` parser support.
- **Integration role:** Re-runs the same parser suite with different caps pairings to verify parsed output negotiation and frame forwarding across format conversions.
- **Risks/study notes:** Large embedded binary arrays are hard to maintain/review; test logic depends on shared global parser context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/jpegparse.c`
- **Purpose:** Unit tests for `jpegparse` frame extraction and metadata-cap parsing robustness.
- **Important symbols/config:** Synthetic marker streams (`garbage`, `entropy`, `APP1 Exif`, `COM`, SOF/EOI), byte-by-byte and all-in-one input strategies, expected parsed caps.
- **Dependencies:** gst-check helper APIs (`gst_check_element_push_buffer_list`, etc.).
- **Integration role:** Verifies parser can recover frames amid garbage, handle marker edge cases (`0xff` stuffing), and publish expected width/height/colorspace/sampling from headers.
- **Risks/study notes:** Uses handcrafted fake streams, so coverage is path-oriented rather than real-image corpus fidelity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/lc3.c`
- **Purpose:** Tests `lc3enc` negotiation/output framing and `lc3dec` PLC behavior.
- **Important symbols/config:** Caps templates for frame-duration variants (`10000us`, `7500us`), `enc_buffer_test()`, delay compensation helper `get_delay_samples()`, PLC gap-event test `dec_plc_test()`.
- **Dependencies:** gst-check pad setup and harness, `gst/audio`.
- **Integration role:** Confirms encoded packet sizing (`frame-bytes` per channel), expected output buffer count with codec delay, and decoder continuity over packet loss events.
- **Risks/study notes:** Buffer-count expectations encode model assumptions about delay and frame math; changes in codec internals could require synchronized test updates.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/line21.c`
- **Purpose:** Validates line-21 caption encode/decode and caption-meta retention/removal.
- **Important symbols/config:** Pipeline harness `line21encoder ... ! line21decoder`, checks for `GstVideoCaptionMeta`, `remove-caption-meta` property behavior.
- **Dependencies:** `gstharness`, `gst/video`.
- **Integration role:** Ensures caption bytes survive round-trip decode and confirms optional stripping of upstream caption metadata.
- **Risks/study notes:** Uses fixed I420/525-line interleaved caps; does not exercise broader format matrix.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mfvideosrc.c`
- **Purpose:** State-transition regression test for `mfvideosrc` reuse across `PLAYING -> READY -> PLAYING`.
- **Important symbols/config:** `check_mf_available()` gate, pipeline `mfvideosrc ! fakevideosink`, waits for `ASYNC_DONE`.
- **Dependencies:** Windows Media Foundation plugin presence and accessible capture device.
- **Integration role:** Prevents regressions where re-entering PLAYING after READY fails due to device/session lifecycle bugs.
- **Risks/study notes:** Hardware/environment dependent; test is skipped when MF/device unavailable. Log string mentions `nvh264dec` (likely copy/paste typo).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpeg2enc.c`
- **Purpose:** Basic smoke test for `mpeg2enc` push-mode encoding path.
- **Important symbols/config:** Custom src/sink pads, EOS synchronization via `GMutex/GCond`, validates output starts with MPEG sequence header bytes (`00 00 01 b3`).
- **Dependencies:** gst-check pad harness, `mpeg2enc` plugin.
- **Integration role:** Verifies successful encode flow from raw I420 input and proper task completion on EOS.
- **Risks/study notes:** Assertions are intentionally minimal on encoded payload semantics beyond header presence.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpeg4videoparse.c`
- **Purpose:** Parser tests for `mpeg4videoparse` including header merging and caps/codec_data detection.
- **Important symbols/config:** Shared parser context (`ctx_factory`, templates, `ctx_headers`), `verify_buffer()` ensuring config header prepended to first frame, stream-detection test validating parsed caps fields.
- **Dependencies:** `parser.h` framework and gst-check.
- **Integration role:** Ensures parser emits parsed MPEG-4 frames with expected negotiated metadata and codec_data extraction.
- **Risks/study notes:** Uses global parser test context; behavior is sensitive to header fixture composition (VOS/GOP boundaries).

