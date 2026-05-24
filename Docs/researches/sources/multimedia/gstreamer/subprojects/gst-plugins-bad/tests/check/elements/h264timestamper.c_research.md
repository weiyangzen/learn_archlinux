# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h264timestamper.c

Source group: `group-024626-6eeea397352c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/dashsink.c`
- **Purpose:** Validates `dashsink` segmentation and DASH output correctness, then replays generated `dash.mpd` to verify timestamp continuity/range.
- **Important symbols/config:** `run_pipeline()`, `seek_pipeline()`, `receive_sample()`, `test_playback()`, `test_dashsink_video_ts`; properties `mpd-root-path`, `target-duration=1`, `use-segment-list=TRUE`.
- **Dependencies:** GStreamer check framework, `playbin3`, `appsink`, `fakesink`, `openh264enc`, GLib temp-dir/file APIs.
- **Integration role:** Covers end-to-end path: encoded test stream -> DASH manifest/segments -> playback timestamp validation.
- **Risks:** Global timestamp state (`first_ts/last_ts/current_rate`) and strict equality on expected segment durations can be brittle if element behavior changes.
- **Study notes:** Useful reference for asserting element `GST_MESSAGE_ELEMENT` structures (`dashsink-new-segment`) and post-run artifact counting in temp directories.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/dtls.c`
- **Purpose:** Tests `dtlsenc`/`dtlsdec` creation and bidirectional encrypted data transfer after key negotiation.
- **Important symbols/config:** `bus_msg_handler()`, `_on_key_received()`, `_wait_for_key_count_to_reach(4)`, `test_data_transfer`; `connection-id`, `is-client`.
- **Dependencies:** `gst/check`, `gstharness`, GLib mutex/cond primitives, DTLS elements.
- **Integration role:** Verifies handshake/event sequencing and payload integrity for both “server” and “client” harness pipelines.
- **Risks:** Concurrency synchronization is central; failures can present as waits/hangs if key or error signaling changes.
- **Study notes:** Good pattern for asynchronous test gating via condvars plus bus error interception.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/faac.c`
- **Purpose:** Unit-tests `faac` encoder output in ADTS and RAW modes.
- **Important symbols/config:** `AUDIO_CAPS_STRING`, `AAC_ADTS_CAPS_STRING`, `AAC_RAW_CAPS_STRING`, `do_test(adts)`; verifies ADTS header fields and RAW `codec_data`.
- **Dependencies:** GStreamer check pad harness style (`gst_check_setup_*`), audio caps, global `buffers` list from gst-check.
- **Integration role:** Ensures encoded buffer framing/headers are compliant and stream properties propagate to caps.
- **Risks:** Tight bit-level assertions may fail on encoder behavior changes; depends on exact frame count (`nbuffers + 1` with EOS flush).
- **Study notes:** Clear example of validating binary headers and caps-side codec metadata together.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/faad.c`
- **Purpose:** Tests `faad` decoder for ADTS and RAW AAC input.
- **Important symbols/config:** `do_test(inbuffer, caps)`, static `raw_data_block`, `adts_header`, `codec_data`; expects PCM buffer size `1024 * 2 * 2`.
- **Dependencies:** GStreamer check pad harness utilities and audio caps handling.
- **Integration role:** Confirms decode path emits expected PCM framing and supports both stream-format negotiation paths.
- **Risks:** Uses minimal synthetic frames and “push twice” assumption for first output; may miss broader decode edge cases.
- **Study notes:** Demonstrates lightweight decoder tests with handcrafted elementary AAC payloads.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/fdkaac.c`
- **Purpose:** Validates `fdkaacenc` profile signaling for ADTS vs RAW output.
- **Important symbols/config:** `AacSample`, `encode_with_caps()`, `aac_codec_data_get_aot()`, tests for `lc`, `he-aac-v1`, `he-aac-v2`.
- **Dependencies:** `appsink` preroll capture, `gst_codec_utils_aac_get_profile()`, pbutils/check APIs.
- **Integration role:** Checks both caps fields (`profile`, `base-profile`) and bitstream-level indicators (ADTS AOT bits, AudioSpecificConfig AOT).
- **Risks:** Contains FIXME comments around HE profile interpretation in RAW/non-BC signaling; behavior may evolve.
- **Study notes:** Strong example of verifying consistency between caps semantics and payload-level signaling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/gdpdepay.c`
- **Purpose:** Tests `gdpdepay` deserialization from GDP stream into events/caps/buffers.
- **Important symbols/config:** `gdpdepay_push_mem_per_byte()`, tests `test_audio_per_byte`, `test_audio_in_one_buffer`, `test_streamheader`.
- **Dependencies:** GDP protocol helpers via `dataprotocol.c`, gst-check pads/events, audio caps.
- **Integration role:** Exercises parser robustness for fragmented input and concatenated packets, including streamheader-in-caps behavior.
- **Risks:** Relies on internal GDP serialization layout and global gst-check `buffers`; streamheader payload comparison is marked FIXME.
- **Study notes:** Valuable for understanding GDP framing order: stream-start -> caps -> segment -> data.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/gdppay.c`
- **Purpose:** Tests `gdppay` serialization, negotiation preconditions, streamheader handling, and optional CRC header checks.
- **Important symbols/config:** `test_audio`, `test_first_no_caps`, `test_first_no_new_segment`, `test_streamheader`, `test_crc`; property `crc-header=TRUE`.
- **Dependencies:** GDP `dataprotocol.c`, gst-check pad harness, caps serialization size checks.
- **Integration role:** Verifies emitted GDP packet sequence and error behavior when mandatory negotiation inputs are missing.
- **Risks:** Test expectations depend on exact packet ordering and implicit segment generation behavior.
- **Study notes:** Good companion to `gdpdepay.c`; together they define expected pay/depay contract.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h263parse.c`
- **Purpose:** Basic parser tests for `h263parse` using shared parser test helpers.
- **Important symbols/config:** `gst_parser_test_normal/drain_single/split/get_output_caps`; caps checks for width/height.
- **Dependencies:** `parser.h` shared framework and gst-check.
- **Integration role:** Confirms parser framing behavior and stream property detection from sample keyframe data.
- **Risks:** Uses truncated sample data intentionally; coverage is narrow and TODO notes missing pull-mode/EOS path tests.
- **Study notes:** Minimal baseline parser test structure reused by more complex parser suites.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h264parse.c`
- **Purpose:** Comprehensive `h264parse` validation across bytestream/avc/avc3, AU/NAL alignment, caps negotiation, SEI metadata, AUD insertion, slicing, corruption handling.
- **Important symbols/config:** Context-driven globals (`ctx_*`), `verify_buffer*()` variants, many `GST_START_TEST` cases, multi-suite `main()` orchestration.
- **Dependencies:** gst-check + `GstHarness`, `parser.h`, `gsth264parser`, `gst/video-sei`, pbutils utilities.
- **Integration role:** Acts as major behavioral contract for parser output format conversion, timestamping/latency assumptions, and metadata extraction (closed captions, user-data SEI, HDR fields).
- **Risks:** High complexity and stateful context switching can hide coupling; strict byte-for-byte checks are sensitive to parser refactors; at least one visible syntax issue in `test_parse_to_avc3_without_sps` (`fail_unless_equals_int (...)` line formatting) is worth rechecking in source tree.
- **Study notes:** This file is the best reference for expected H.264 parser behavior under varied real-world stream forms.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h264timestamper.c`
- **Purpose:** Tests `h264timestamper` when incoming DTS or PTS is missing/inconsistent.
- **Important symbols/config:** `create_keyframe_with_sps_pps()`, `test_input_dts_none`, `test_input_pts_none`; asserts valid PTS/DTS and `PTS >= DTS`.
- **Dependencies:** `GstHarness`, H.264 sample NAL arrays, gst-check.
- **Integration role:** Guards timestamp synthesis/regression behavior for downstream muxers/decoders requiring DTS.
- **Risks:** Only keyframe-style inputs are tested; no B-frame reordering scenarios.
- **Study notes:** Focused regression tests for timestamp recovery correctness rather than bitstream parsing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h265parse.c`
- **Purpose:** Broad `h265parse` coverage: parsing, caps detection, HDR/HDR10+ SEI handling and expiry, alignment conversions, latency/discont behavior, HVCC packetized corruption filtering.
- **Important symbols/config:** `verify_buffer_bs_au`, HDR meta checks, harness helpers (`bytestream_set_caps`, `bytestream_push_first_au_*`), two-suite `main()`.
- **Dependencies:** `parser.h`, `GstHarness`, `gst/video-sei`, pbutils codec helpers.
- **Integration role:** Defines expected contract for HEVC parser across bytestream and packetized (`hvc1`) workflows, including metadata-to-caps transitions.
- **Risks:** Strict stream byte expectations and multiple state machines (AU assembly, HDR SEI expiry) can become brittle on parser internals changes.
- **Study notes:** Strong practical template for testing parser latency and metadata lifecycle transitions across AUs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/h266parse.c`
- **Purpose:** Validates `h266parse` (VVC) parsing, AU/NAL transformations, bytestream<->`vvc1`/`vvi1` conversions, latency/discont/drain behavior, and packetized corruption dropping.
- **Important symbols/config:** `annexb_to_length_prefixed()`, `composite_buffer_vvc1()`, transform tests (`test_transform_*`), codec-data fixtures (`h266_vvc1_codec_data`, `h266_vvi1_codec_data`), multi-suite `main()`.
- **Dependencies:** `parser.h`, `GstHarness`, `gsth266parser`, `gst/video-sei`.
- **Integration role:** Establishes modern VVC parser interoperability contracts, including codec_data generation/consumption and resilience to malformed packetized input.
- **Risks:** Very fixture-heavy binary checks; behavior tied to exact NAL ordering and codec_data layout.
- **Study notes:** Good source for understanding expected VVC container signaling and parser conversion semantics in GStreamer.

