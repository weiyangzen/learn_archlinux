# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avfsources-videometa.c

Source group: `group-024622-36d19c897191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/av1parse.h`
- **Purpose:** Fixture header for AV1 parser tests; contains embedded byte streams and expected size tables.
- **Important symbols/config:** `stream_annexb_av1`, `stream_no_annexb_av1`, `stream_annexb_av1_tu_len`, `stream_no_annexb_av1_len`, `stream_av1_frame_size`, `stream_av1_obu_size`.
- **Dependencies:** Only `gst/gst.h` for GLib/GStreamer integer types (`guint8`, `guint32`, `gsize`).
- **Integration role:** Likely included by AV1 parser check files to validate TU/frame/OBU splitting against fixed golden vectors.
- **Risks:** Very large hardcoded blobs are hard to audit/update; mutable `static` arrays (not `const`) can be accidentally modified in tests; table/data mismatches can silently invalidate assertions.
- **Study notes:** Treat this as test data, not logic. Cross-check that all size arrays sum/match expected stream extents in the consuming test.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avfdeviceidentity.c`
- **Purpose:** Validates AVFoundation device identity behavior for `avfvideosrc` (unique-id correctness, deprecated `device-index` behavior, enumeration stability, screen-device provisioning).
- **Important symbols/config:** `AvfDeviceInfo`, `collect_avf_devices`, `open_device_by_unique_id_and_check_unique_id`, `fail_if_avf_device_mapping_changed`; env gates `CI` and `GST_AVF_ENABLE_DEVICE_INDEX_STRESS`.
- **Dependencies:** GStreamer check framework, `gstappsink`, `GstDeviceMonitor`, macOS entry wrapper via `gst_macos_main_simple` on `TARGET_OS_OSX`.
- **Integration role:** Black-box element tests that exercise runtime probing/opening paths and property wiring from `GstDevice` to created source elements.
- **Risks:** Hardware/permission/environment dependent and potentially flaky; order-based checks assume first two devices remain meaningful; warning-pattern checks for deprecated property are sensitive to log text changes.
- **Study notes:** Test registration is intentionally selective: unique-id stability disabled on CI, stress tests opt-in via env var.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avfsources-videometa.c`
- **Purpose:** Verifies `GstVideoMeta` negotiation behavior for `avfassetsrc` and `avfvideosrc` (requested vs non-requested meta, plus reconfigure path).
- **Important symbols/config:** `PipelineObservation`, `ReconfigureObservation`, `run_pipeline`, `run_avfassetsrc_reconfigure_pipeline`, `reconfigure_sink_query/probe`; per-run 5s timeout, case timeout 20s.
- **Dependencies:** GStreamer check + video API, pad query/probe APIs, optional macOS wrapper.
- **Integration role:** Ensures AVF sources preserve zero-copy-compatible padded layout only when downstream advertises `GST_VIDEO_META_API_TYPE`.
- **Risks:** Live capture and permissions can hang/fail; behavior varies by available elements (`fakevideosink`, `avfassetsrc`, `avfvideosrc`) and platform; CI excludes avfvideosrc coverage.
- **Study notes:** Reconfigure test is especially valuable because it checks dynamic renegotiation after initial non-requested allocation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpaafdepay.c`
- **Purpose:** Unit-tests AVTP AAF depayloader correctness for parsing, caps/events emission, property handling, and rejection of invalid input.
- **Important symbols/config:** `setup_harness`, `create_input_buffer`, tests for invalid AVTPDU/audio features/events/buffer/property; fixed streamid `0xDEADC0DEDEADC0DE`.
- **Dependencies:** `libavtp` (`avtp.h`, `avtp_aaf.h`) and `gst_harness`.
- **Integration role:** Protects depayloader behavior at packet boundary and negotiation boundary (`STREAM_START`, `CAPS`, `SEGMENT`).
- **Risks:** Strict caps string comparisons can break on benign formatting/order changes; initial accepted packet establishes expected audio format for later rejection checks.
- **Study notes:** Good reference for expected raw output caps (`S16BE`, `48000`, `2ch`, interleaved).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpaafpay.c`
- **Purpose:** Unit-tests AVTP AAF payloader packet construction and property plumbing.
- **Important symbols/config:** Harness pipeline sets `streamid`, `mtt`, `tu`, `processing-deadline`, `timestamp-mode`; verifies header fields and passthrough PTS.
- **Dependencies:** `libavtp` AAF helpers and `gst_harness`.
- **Integration role:** Confirms raw audio input is converted into correctly formed AAF AVTP stream PDUs.
- **Risks:** Bytewise header comparison is strict; any implementation-side default/bitfield behavior change can break tests even if interoperable.
- **Study notes:** `test_properties` gives a concise property contract surface for this element.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcrfbase.c`
- **Purpose:** White-box tests for CRF base internals: PDU validation, base frequency multipliers, and average-period computation across edge cases.
- **Important symbols/config:** Direct inclusion of implementation (`gstavtpcrfbase.c`), `generate_crf_pdu`, `validate_crf_pdu`, `calculate_average_period`, `get_base_freq_multiplier`.
- **Dependencies:** `libavtp_crf`, GStreamer check/harness, direct access to `GstAvtpCrfThreadData`.
- **Integration role:** Guards core CRF timing math and state transitions used by CRF-related elements.
- **Risks:** Tight coupling to private internals makes tests brittle to refactors; floating-point exactness assertions can be platform/compiler sensitive.
- **Study notes:** Includes explicit tests for sequence gaps, monotonicity, rounding behavior, and 64-bit timestamp overflow handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcrfcheck.c`
- **Purpose:** Tests `avtpcrfcheck` filtering behavior using CRF timing context against AVTP CVF/AAF packet timestamps.
- **Important symbols/config:** `setup_harness` with `drop_invalid=1`; helpers to fill AVTP video/audio PDUs and mutate timestamps; `packet_socket_allowed()` runtime gate.
- **Dependencies:** `libavtp` (CRF/AAF/CVF), CRF util header, socket APIs (`AF_PACKET`) for capability gating.
- **Integration role:** Verifies runtime drop/pass decisions for synchronized traffic and property handling.
- **Risks:** Platform/privilege dependence (packet socket); tests may be skipped in restricted environments, reducing coverage.
- **Study notes:** Uses harness element state (`thread_data.average_period/current_ts`) to emulate CRF lock state before pushing packets.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcrfsync.c`
- **Purpose:** White-box tests for CRF synchronization element timestamp rewriting and MR-bit/timestamp field updates.
- **Important symbols/config:** Direct inclusion of `gstavtpcrfsync.c`; `set_avtp_tstamp`, `set_avtp_mr_bit`, `test_crf_tstamps` with `buffer_tstamps` struct.
- **Dependencies:** `libavtp` AAF/CVF/CRF utilities, harness, socket capability gate (`packet_socket_allowed`).
- **Integration role:** Ensures synchronized output timestamps (buffer PTS/DTS + AVTP fields) follow CRF-derived timing.
- **Risks:** Behavior tied to internal state (`average_period`, `current_ts`) and exact expected arithmetic; environment gating can skip timing-path tests.
- **Study notes:** Separates AAF vs CVF/H264 behavior, including handling of invalid DTS and optional H264 timestamp field semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/avtpcrfutil.c`
- **Purpose:** Tests CRF utility helpers for buffer-size validation and timestamp extraction/validity checks.
- **Important symbols/config:** `buffer_size_valid`, `get_avtp_tstamp`, `h264_tstamp_valid`; uses handcrafted AVTP AAF/CVF PDUs.
- **Dependencies:** AVTP headers plus CRF base/util headers.
- **Integration role:** Provides low-level correctness coverage shared by CRF sync/check/base behavior.
- **Risks:** Threshold assumptions for minimum buffer sizes and subtype handling are strict; utility contract changes can cascade into many failures.
- **Study notes:** Good quick entry point to understand AVTP subtype-specific timestamp rules (`TV`, H264 `PTV`, format subtype checks).

