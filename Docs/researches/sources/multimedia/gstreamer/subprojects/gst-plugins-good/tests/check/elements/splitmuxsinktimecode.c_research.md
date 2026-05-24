# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/splitmuxsinktimecode.c

Source group: `group-025066-f8d305ecad0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpst2022-1-fecdec.c`
- **Purpose:** Unit-tests `rtpst2022-1-fecdec` recovery behavior for SMPTE ST 2022-1 2D FEC (row, column, combined, variable payload lengths).
- **Important symbols/config:**
  - `make_fec_sample()` crafts synthetic FEC RTP payload headers via `GstBitWriter` (fields: SN base, length recovery, PT recovery, D/offset/NA, TS recovery).
  - `make_media_sample()` builds media RTP packets (PT=33).
  - `pull_and_check()` validates seq/ts/PT/payload and queue depth.
  - Tests: `test_row`, `test_column`, `test_2d`, `test_variable_length`.
  - `_xor_mem()` computes XOR parity for variable-length test vectors.
- **Dependencies:** `gstcheck`, `gstharness`, `gstrtpbuffer`, `gst/base` bit reader/writer utilities.
- **Integration role:** Verifies decoder emits recovered packets at correct sequence points and handles out-of-order FEC/media arrival and chained recovery.
- **Risks/edge cases:** Tests rely on hand-built bitfields and tiny payloads (mostly 1 byte), so malformed-header/large-payload edge cases are only partially covered.
- **Study notes:** Good reference for ST2022-1 header layout in practice and expected queue semantics during delayed reconstruction.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpst2022-1-fecenc.c`
- **Purpose:** Validates `rtpst2022-1-fecenc` FEC packet generation for row/column modes and output scheduling.
- **Important symbols/config:**
  - `Rtp2DFecHeader` + `parse_header()` decode generated FEC payload header fields.
  - `pull_and_check()` asserts generated FEC metadata (seq base/PT/timestamp/D/offset/NA/payload XOR).
  - `test_row`: row-only FEC (`enable-column-fec=FALSE`, `columns=3`).
  - `test_columns`: column-only FEC (`enable-row-fec=FALSE`, `rows=3`, `columns=3`) and verifies when FEC packets appear across repair windows.
- **Dependencies:** Same RTP/check stack as decoder tests.
- **Integration role:** Ensures encoder emits compliant parity packets consumable by `rtpst2022-1-fecdec`.
- **Risks/edge cases:** No broad matrix of payload sizes/timestamps/SSRC changes; mostly deterministic 3x3 patterns.
- **Study notes:** Useful to understand timing/distribution rules for column FEC emission (not emitted immediately for first grid completion).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpstorage.c`
- **Purpose:** Tests `rtpstorage` buffering and packet retrieval APIs used by FEC decoders.
- **Important symbols/config:**
  - Internal API access via `"internal-storage"` property:
    - `rtp_storage_get_packets_for_recovery()`
    - `rtp_storage_put_recovered_packet()`
  - `create_rtp_packet()` sets PT/SSRC/seq/timestamp/DTS.
  - Coverage includes resize/retention, redundant packet suppression, unknown SSRC handling, loss patterns, recovered reinsertion, multi-SSRC behavior, and concurrent stress.
- **Dependencies:** `gstcheck`, `gstharness`, RTP libs, internal headers `gstrtpstorage.h`/`rtpstorage.h`.
- **Integration role:** Core support layer for ULPFEC and related recovery elements; these tests validate storage semantics needed for deterministic reconstruction.
- **Risks/edge cases:** Uses pointer identity checks on buffers; concurrency stress is probabilistic (race detection may vary by environment).
- **Study notes:** Loss-pattern tests encode expected recovery windows explicitly; good map of intended storage policy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtptimerqueue.c`
- **Purpose:** Verifies ordering and mutation semantics of internal `RtpTimerQueue`.
- **Important symbols/config:**
  - APIs under test: `set_timer`, `set_deadline`, `find`, `pop_until`, `update_timer`, `insert`, `dup`, `length`.
  - Checks linked-list ordering by seqnum/deadline interactions and timeout/offset math.
- **Dependencies:** `gst/check`, internal header `gst/rtpmanager/rtptimerqueue.h`.
- **Integration role:** Supports RTP retransmission/loss-timer logic in RTP manager components.
- **Risks/edge cases:** Focuses on structural invariants; does not test multi-thread safety or large-scale timer churn.
- **Study notes:** Clear examples of “move toward head/tail” rescheduling rules.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpulpfec.c`
- **Purpose:** End-to-end tests for `rtpulpfecdec` recovery, including interaction with `rtpstorage`.
- **Important symbols/config:**
  - Harness pipeline: `rtpstorage ! rtpulpfecdec ! identity`.
  - Helpers: `push_lost_event()`, `lose_and_recover_test()`, `expect_recovered_packets()` (`packet-recovered` signal assertions).
  - Tests cover:
    - single FEC recovery (short/long masks),
    - recovery through multiple FEC packets and recursive recovery,
    - push failure propagation,
    - invalid FEC/header cases (size mismatch, E bit),
    - recovered PT mismatch logic,
    - no-buffer storage response.
- **Dependencies:** `gstcheck`, `gstharness`, RTP libs, sample packet fixtures from `packets.h`.
- **Integration role:** Validates decoder behavior under real loss signaling (`GstRTPPacketLost`) and storage-backed recovery.
- **Risks/edge cases:** Relies on static sample payload corpus; malformed variants are selective.
- **Study notes:** Strong reference for expected downstream `GstRTPPacketLost` propagation rules and decoder stats (`recovered`/`unrecovered`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpvp8.c`
- **Purpose:** Tests VP8 RTP payloader/depayloader behavior (headers, metadata mapping, gap event handling, packet splitting flags).
- **Important symbols/config:**
  - Buffer constructors with controllable PictureID width (none/7/15), S/marker bits.
  - `add_vp8_meta()` injects `GstVP8Meta` for temporal scalability fields.
  - Payloader tests validate header bytes, picture-id continuity, TL0PICIDX continuity across resets/flush, and `DELTA_UNIT` flag on split output.
  - Depayloader tests validate GAP event policy for RTP loss vs picture-id gaps and incomplete frames.
- **Dependencies:** `gstcheck`, `gstharness`, custom meta registration (`gst_meta_register_custom_simple("GstVP8Meta")`).
- **Integration role:** Guards interoperability-sensitive RTP header semantics for WebRTC-like VP8 streams.
- **Risks/edge cases:** Test vectors are handcrafted single-frame-like payloads; broader codec bitstream variability isn’t exercised.
- **Study notes:** Good practical map of how picture-id and temporal-layer metadata should survive payloading/depayloading decisions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpvp9.c`
- **Purpose:** Tests VP9 RTP pay/depay behavior for flexible/non-flexible mode, picture-id gap handling, SVC layer merge, and SS signaling.
- **Important symbols/config:**
  - Handcrafted RTP packets for flexible and non-flexible depayloading paths.
  - `create_rtp_vp9_buffer_full()` toggles B/E/marker and inserts picture IDs.
  - GAP tests mirror VP8 logic, including `hide-picture-id-gap` behavior and `no-packet-loss` marker in gap events.
  - SVC tests validate merging base/enhancement layers and forgiving invalid SID streams.
  - Payloader tests validate `DELTA_UNIT` and hardcoded SS (spatial scalability) fields across VP9 profiles 0–3.
- **Dependencies:** `gstcheck`, `gstharness`, `gstrtpbuffer`.
- **Integration role:** Ensures RTP VP9 behavior stays compatible with real-world endpoint quirks and scalable streams.
- **Risks/edge cases:** Some scalability test templates are commented-out (not yet covered), reducing TS/SVC matrix depth.
- **Study notes:** Especially useful for “interop over strictness” behavior (invalid SID forgiveness).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/shapewipe.c`
- **Purpose:** Functional test for `shapewipe` transition element with explicit mask-driven alpha application.
- **Important symbols/config:**
  - Manual pad setup (`video_sink`, `mask_sink`, `src`) using static pad templates.
  - `on_chain()` captures produced output buffer for inspection.
  - Generates GRAY8 mask with four threshold regions and AYUV input frame; validates output alpha for multiple `position` values (0.0, 0.1, 0.34, 0.67, 1.0).
- **Dependencies:** `gstcheck`; direct pad-level test style (no harness).
- **Integration role:** Verifies core transition math and pad negotiation in a controlled synthetic setup.
- **Risks/edge cases:** Single resolution/format only; no timing/framerate dynamics or streaming jitter scenarios.
- **Study notes:** Clear demonstration of expected per-pixel threshold gating behavior tied to `position`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/souphttpsrc.c`
- **Purpose:** Integration tests for `souphttpsrc` over local HTTP/HTTPS servers plus one external ICY stream test.
- **Important symbols/config:**
  - Cross-version libsoup compatibility macros (Soup2/Soup3).
  - Local `SoupServer` with paths for status codes, redirects, auth endpoints, cookies, and optional error bodies.
  - `run_test()` builds `souphttpsrc ! fakesink`, checks EOS/error mapping, first-buffer offset, redirect behavior, TLS trust setup, auth credentials.
  - Auth callbacks: `basic_auth_cb`, `digest_auth_cb`.
- **Dependencies:** `libsoup`, `glib`, `gstcheck`; test cert/key files.
- **Integration role:** Validates networking behavior and HTTP semantics expected by `souphttpsrc`.
- **Risks/edge cases:** External ICY test depends on internet availability/service stability; may be flaky. Global mutable test state (`redirect`, `cookies`, `user_id`, `user_pw`) assumes serialized test execution.
- **Study notes:** Strong reference for how source maps HTTP failures into GStreamer error messages and how redirect/auth toggles are expected to work.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/spectrum.c`
- **Purpose:** Verifies `spectrum` element output messages across sample formats S16/S32/F32/F64.
- **Important symbols/config:**
  - Manual pad setup with caps templates; `post-messages=TRUE`, `interval=10ms`, `bands=256`, `threshold=-80`.
  - Synthesizes 1-second 11025 Hz periodic waveform at 44.1kHz and inspects `"spectrum"` bus message magnitudes.
  - Expects strongest energy near middle bands (`bands/2`, `bands/2 - 1`) and low energy elsewhere.
- **Dependencies:** `gst/audio`, `gstcheck`.
- **Integration role:** Confirms format-independent DSP/message behavior and passthrough buffer handling.
- **Risks/edge cases:** Assertion thresholds are coarse and may be sensitive to implementation changes in windowing/FFT scaling.
- **Study notes:** Good baseline for validating message schema (`magnitude`, `endtime`) and qualitative spectral placement.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/splitmuxsink.c`
- **Purpose:** Comprehensive test suite for `splitmuxsink` file splitting, playback continuity, pad lifecycle, async finalize, muxer pad mapping, EOS corner cases, and keyframe-request policy.
- **Important symbols/config:**
  - Temp-dir fixtures (`tempdir_setup/cleanup`) and file counting.
  - `run_pipeline()` watches EOS/error and fragment info messages (`splitmuxsrc-fragment-info` / `splitmuxsink-fragment-closed`) with expected offsets/durations.
  - `test_playback()` uses `playbin` + appsink to verify timestamp monotonicity forward/reverse.
  - Key tests:
    - basic splitting (`max-size-time`),
    - missing timestamp error path,
    - cleanup on downstream sink state failure,
    - multiple video streams (`video_aux_*`),
    - `async-finalize=true`,
    - `muxer-pad-map`,
    - EOS with no buffers,
    - keyframe request behavior (`send-keyframe-requests`) via upstream force-key-unit probe.
- **Dependencies:** `gstcheck`, `gstapp`, `gstvideo`, filesystem APIs; various runtime plugins (`theoraenc`, `oggmux`, `qtmux`, `vp8enc`, etc.).
- **Integration role:** High-value regression suite for production file segmentation behavior and muxer coordination.
- **Risks/edge cases:** Plugin availability gates many tests; reverse playback reliability caveats acknowledged in comments.
- **Study notes:** Excellent reference for splitmux fragment message contracts and expected force-key-unit signaling patterns.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/splitmuxsinktimecode.c`
- **Purpose:** Extends splitmux tests to **timecode-based** segmentation (`max-size-timecode`) including drop-frame framerate scenarios.
- **Important symbols/config:**
  - Similar infra to `splitmuxsink.c` (temp dirs, playback validation, upstream FKU probes).
  - `splitmuxsink_split_by_keyframe_timecode()` checks fragment counts and FKU behavior under timecode cut points.
  - 29.97fps and 25fps long-run tests verify frame distribution per segment and FKU timestamps against expected running-time boundaries.
  - Uses `timecodestamper drop-frame=true`.
- **Dependencies:** same base + `timecodestamper`; skips heavy tests under Valgrind (`RUNNING_ON_VALGRIND`).
- **Integration role:** Protects correctness of SMPTE-like timecode segmentation logic in splitmux workflows.
- **Risks/edge cases:**
  - Two “not_equal_duration” tests appear to call the helper with `TRUE` (same as equal-duration path), suggesting potential test parameter bug.
  - High frame-count tests may be runtime-heavy/flaky on constrained CI.
- **Study notes:** Key file for understanding timecode-driven split boundaries vs pure clock-time splitting and expected keyframe-request timing.

