# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcvfdepay.c

Source group: `group-024623-0501f11a52ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcvfdepay.c`
- **Purpose**: Exhaustive unit coverage for `avtpcvfdepay` (AVTP CVF H.264 depayloader), especially buffering/flush behavior, FU-A reassembly, sequence gaps, malformed input handling, and EOS interactions.
- **Key symbols/config**:
  - `AVTP_CVF_H264_HEADER_SIZE`, `STREAM_ID`.
  - Helpers: `fill_nal`, `check_nal_filling`, `nal_size`, `nal_type`, `fetch_nal`.
  - Heavy use of AVTP fields (`TV`, `M`, `SEQ_NUM`, `H264_TIMESTAMP`, `STREAM_DATA_LEN`) via `avtp_cvf_pdu_set`.
- **Dependencies**: `gstcheck`, `gstharness`, `libavtp` (`avtp.h`, `avtp_cvf.h`).
- **Integration role**: Verifies depayloader contract expected by downstream H.264 decoders: output framing, timestamp transfer (`DTS`/`PTS`), and safe recovery from broken packetization.
- **Risk focus covered**:
  - Missing/invalid start/end FU-A bits.
  - Sequence discontinuity and fragment loss.
  - Invalid AVTP subtype/version/SV/stream ID/stream length/NAL types.
  - Output flush rules when `M` or EOS encountered.
- **Study notes**:
  - Behavior is intentionally conservative: bad fragments are dropped; previously buffered complete units may still flush.
  - Large-NAL test (`fragmented_big`) validates 4-byte NAL length scaling and long fragment chains.
  - Property test confirms `streamid` plumbing.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcvfpay.c`
- **Purpose**: Unit tests for `avtpcvfpay` H.264 payloader serialization into AVTP CVF packets, including fragmentation, timestamp shaping, caps validation, and property behavior.
- **Key symbols/config**:
  - `generate_caps(nal_size_len)` builds AVC `codec_data`.
  - Packet comparison helpers: `compare_h264_avtpdu`, `check_nal_filling`, `add_nal`, `add_nal_2`.
  - Property-heavy pipelines (`mtt`, `tu`, `mtu`, `processing-deadline`, `measurement-interval`, `max-interval-frames`).
- **Dependencies**: GStreamer harness/check + AVTP CVF headers.
- **Integration role**: Protects payload-format correctness and timing behavior expected by AVTP network sinks/receivers and matching depayloaders.
- **Risk focus covered**:
  - Invalid/missing `codec_data`, invalid caps version/size.
  - Zero-size and incomplete NAL handling.
  - Correct `M` flag and `SEQ_NUM` progression.
  - Fragment boundary math with MTU and FU-A header overhead.
  - DTS spreading across measurement intervals.
- **Study notes**:
  - Tests explicitly document non-obvious fragmentation math (first NAL byte consumed into FU indicator/header semantics).
  - Edge case tests enforce continuity when single-NAL and fragment outputs interleave.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpsink.c`
- **Purpose**: Minimal property sanity test for `avtpsink`.
- **Key symbols/config**: validates `ifname`, `address`, `priority` set/get.
- **Dependencies**: `gstcheck` only.
- **Integration role**: Guards public property interface stability for AVTP sink configuration.
- **Risk notes**:
  - Assertion for priority uses `fail_unless (val, priority)` instead of equality macro; weaker/possibly mistaken check style.
  - No data-path/network behavior validation.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpsrc.c`
- **Purpose**: Minimal property round-trip test for `avtpsrc`.
- **Key symbols/config**: `ifname`, `address`.
- **Dependencies**: `gstcheck`.
- **Integration role**: Ensures source element property API is writable/readable.
- **Risk notes**: No packet ingest/output semantics tested; only construction/property layer is covered.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avwait.c`
- **Purpose**: Behavioral tests for `avwait` synchronization/gating of audio+video based on running-time/timecode and runtime `recording` toggles.
- **Key symbols/config**:
  - Global scenario controls (`mode`, `recording`, `target_running_time`, `target_tc`, `end_tc`, `audio_late`).
  - Producer threads: `push_abuffers`, `push_vbuffers`.
  - Output chain functions collect first/last timestamps for assertions.
- **Dependencies**: `gstcheck`, audio/video libs, threads.
- **Integration role**: Validates cross-stream alignment and record-window behavior used in timed capture/record pipelines.
- **Risk focus covered**:
  - Switching `recording` true/false mid-stream.
  - Mode 0/1/2 semantics (timecode/runtime/direct behavior).
  - Late-audio alignment.
- **Study notes**:
  - Tests are timing-model-driven (synthetic timestamps), not wall-clock scheduling.
  - Strong emphasis on start/end boundary correctness of emitted segments.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/camerabin.c`
- **Purpose**: Large integration suite for `camerabin` covering still capture, video recording, previews, tags, caps negotiation, filters, idle state, filename switching, and photography interface paths.
- **Key symbols/config**:
  - Custom test elements:
    - `GstTestCameraSrc` (`GstBaseCameraSrc` subclass) to control pad caps/query behavior.
    - `GstTestVideoSrc` (`GstPushSrc` + `GstPhotography`) to test `prepare_for_capture` and resolution restriction behavior.
  - Core helpers: `wait_for_element_message`, `check_file_validity`, `check_preview_image`, `wait_for_idle_state`.
  - Temp file naming utilities and cleanup paths.
- **Dependencies**:
  - Core GStreamer + check framework + `basecamerabinsrc`, `photography`, `pbutils`.
  - Runtime plugin availability checks (`jpegenc`, `theoraenc`, `vorbisenc`, `oggmux`).
- **Integration role**: End-to-end contract test across camera source wrappers, encoding/muxing, metadata persistence, and bus message API (`image-done`, `video-done`, preview messages).
- **Risk focus covered**:
  - Mode switching image/video cycles.
  - Per-capture caps changes and multi-capture sequencing.
  - Tag embedding/validation (including jpegparse workaround).
  - Filter insertion points (viewfinder/image/video/audio/preview).
  - Location race regression (`test_image_location_switching`).
- **Study notes**:
  - This file acts more like system/integration tests than unit tests.
  - Real file I/O and long timeouts make it heavier and more environment-sensitive than typical harness tests.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/cccombiner.c`
- **Purpose**: Tests `cccombiner` aggregator behavior merging video buffers with caption streams (CEA-708 cc_data), including scheduling, padding strategy, framerate conversion, EOS, and caps transitions.
- **Key symbols/config**:
  - Test caps variants (`foo/bar` at 0/25/60 fps, caption caps).
  - Optional signal path via `emit-signals` + `samples-selected` callback.
  - Properties exercised: `schedule`, `output-padding`, `cea608-padding-strategy`.
- **Dependencies**: `gstcheck`, `gstharness`, `GstAggregator`, video caption meta.
- **Integration role**: Ensures downstream sees video with consistent caption metadata injection under varied timing/caps conditions.
- **Risk focus covered**:
  - No-duration input buffering lag.
  - Proper metadata presence/type/size.
  - Field padding behavior at 60fps.
  - 50fps caption to 25fps video tuple packing.
  - Serialized event + caps change while data pending.
- **Study notes**:
  - `video_caps_change` is a strong regression guard for tricky aggregator state transitions.
  - Uses direct pad-level events/chains for fine control beyond harness push/pull.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/ccconverter.c`
- **Purpose**: Deep conversion matrix and framerate-scaling tests for `ccconverter` among CEA-608 raw/s334-1a and CEA-708 cc_data/CDP formats, including timecode propagation and overflow behavior.
- **Key symbols/config**:
  - Negotiation tests: `cdp_requires_valid_framerate`, `framerate_passthrough`, `framerate_changes`.
  - Conversion harness helpers: `check_conversion_multiple`, `check_conversion_tc_passthrough`.
  - Extensive byte-exact expected payloads (checksums, sequence counters, packet splitting/merging).
  - `FLAG_SEND_EOS` to flush pending split state.
- **Dependencies**: `gstcheck`, `gstharness`, `gst/video` timecode APIs.
- **Integration role**: Validates protocol correctness for broadcast caption interoperability and framerate adaptation edge cases.
- **Risk focus covered**:
  - Invalid negotiation combos and unsupported framerate transforms.
  - CDP checksum/counter correctness under scaling.
  - Field-specific conversions and control-code remapping.
  - Buffer-overflow behavior in internal field queues.
- **Study notes**:
  - Most stringent tests in this batch for byte-level determinism.
  - Naming oddity: suite/main are named `ccextractor` in this file (likely legacy copy artifact), worth verifying for maintainability.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/ccextractor.c`
- **Purpose**: Tests `ccextractor` splitting caption metadata out of video buffers onto dynamic `caption` pad while preserving original video flow.
- **Key symbols/config**:
  - `VIDEO_CAPS_STR`, expected caption caps for cc_data and cdp.
  - Dynamic pad handling via `pad-added` callback.
  - Caption format switch test via different `GstVideoCaptionMeta` types.
- **Dependencies**: `gstcheck`, `gstharness`, `gst/video`.
- **Integration role**: Verifies bridge between in-band video caption meta and standalone caption stream branch in pipelines.
- **Risk focus covered**:
  - No-caption pass-through.
  - Caption presence only on some buffers.
  - Format change propagation (`CEA708_RAW` -> `CEA708_CDP` caps).
  - Timecode meta passthrough to both branches.
- **Study notes**:
  - Good targeted dynamic-pad coverage.
  - Keeps checks mostly at metadata/caps level, not decode semantics.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/clockselect.c`
- **Purpose**: Property and provider-clock tests for `clockselect` AVTP utility element.
- **Key symbols/config**:
  - `clock-id` variants tested: `tai`, `realtime`, `monotonic`, plus `ptp` property setup.
  - `ptp-domain` property validation.
- **Dependencies**: `gstcheck`, `gstharness`.
- **Integration role**: Confirms selected clock type is exposed to pipelines as intended.
- **Risk notes**:
  - Tests only selection/property wiring, not runtime sync quality or PTP clock acquisition behavior.
  - `ptp` mode checks property value, not actual provided clock instance behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/cudaconvert.c`
- **Purpose**: GPU conversion smoke/compatibility tests for `cudaconvertscale` across many YUV/RGB format pairs through upload/convert/download path.
- **Key symbols/config**:
  - Format matrices: `YUV_FORMATS`, `RGB_FORMATS`.
  - Pipeline template in `run_convert_pipelne` (`videotestsrc -> cudaupload -> cudaconvertscale -> cudadownload`).
  - Env gates: `ENABLE_CUDA_CONVERSION_TEST`, optional `ENABLE_CUDA_VISUAL_TEST`.
- **Dependencies**: CUDA GStreamer elements available at runtime, plus core `gstcheck`.
- **Integration role**: Broad format-interoperability regression detector for CUDA conversion backend.
- **Risk notes**:
  - Disabled by default; coverage depends on environment variables and GPU availability.
  - Validates successful execution, not pixel-accuracy (unless manually visualized).
- **Study notes**:
  - Useful as deployment-time compatibility suite; weak for deterministic CI unless GPU runners are provisioned.

