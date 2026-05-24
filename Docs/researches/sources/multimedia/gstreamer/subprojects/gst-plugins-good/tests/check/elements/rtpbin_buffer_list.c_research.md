# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpbin_buffer_list.c

Source group: `group-025063-16b0ffefce2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtp-payloading.c`

- **Purpose**
  - Large cross-codec RTP pay/depay integration test suite: builds `appsrc -> pay -> depay -> fakesink` pipelines and validates basic pass-through, fragmentation/list behavior, caps quirks, event propagation, and selected regression behaviors.
- **Important symbols/config**
  - `rtp_pipeline` struct + helpers: `rtp_pipeline_create/run/destroy/test`.
  - `rtp_pipeline_enable_lists()`, `rtp_pipeline_chain_list()` and `chain_list_bytes_received` validate buffer-list payload accounting.
  - Event probes: `pay_event_probe_cb`, `depay_event_probe_cb` verify custom downstream event survives pay/depay serialization.
  - `LOOP_COUNT` (set to `1`) affects byte-count assertions.
  - Many codec-specific `GST_START_TEST(...)` entries (iLBC/GSM/AMR/H26x/H264/H265/KLV/JPEG/VP8/VP9/etc).
- **Dependencies**
  - GStreamer check/harness APIs, RTP buffer helpers, base/audio libs.
  - Plugin availability for each pay/depay pair and optional encoders (`jpegenc`, `videotestsrc`, etc.).
- **Integration role**
  - Acts as broad “wire compatibility” regression net for gst-plugins-good RTP elements, especially around caps handling and packetization edge cases.
- **Risks / fragile points**
  - Many tests use synthetic/minimal payloads; can miss bitstream-realistic failures.
  - Buffer-list byte checks rely on assumptions about payload memory layout (“last memory block”); internal memory layout changes may break tests without real functional regressions.
  - Some comments indicate known oddities/FIXMEs (e.g., H264/H265 caps strictness, duplicate SPS/PPS observations).
- **Study notes**
  - Useful entry points: `rtp_h264depay_run()` (format conversion behavior), KLV fragmented packet-loss test, and config-interval backward-compat tests for H264/H265 (`G_TYPE_INT` vs legacy uint usage).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpbin.c`

- **Purpose**
  - Unit tests for `rtpbin`/`rtpsession` lifecycle semantics: request-pad creation/cleanup, internal session persistence rules, callback extension points, EOS/RTCP BYE behavior, and shutdown robustness.
- **Important symbols/config**
  - Cleanup-focused tests: `test_cleanup_send`, `test_cleanup_recv`, `test_cleanup_recv2`.
  - `CleanupData`, `pad_added_cb`, `pad_removed_cb`, `chain_rtp_packet()` drive dynamic pad creation/removal checks.
  - Callback-path tests: `request-rtp-encoder`, `request-rtp-decoder`, `request-aux-sender`, `request-aux-receiver`.
  - `test_sender_eos` uses `GstTestClock` to assert SR/SDES generation and BYE emission on EOS.
  - `test_quick_shutdown` loops 1000x with harness to catch teardown races.
- **Dependencies**
  - `gstcheck`, `gstharness`, `gsttestclock`, RTP/RTCP buffer APIs.
  - Internal `gstcheck` globals (`buffers`, `check_mutex`) used by sink pad setup helpers.
- **Integration role**
  - Guards `rtpbin` session/pad state machine correctness under dynamic pad request/release and state transitions.
- **Risks / fragile points**
  - Some checks inspect internal pad counters (`numsinkpads`, `numsrcpads`), sensitive to internal architectural changes.
  - Concurrency timing around pad-added/pad-removed and condition waits can be flaky if signaling order changes.
- **Study notes**
  - Good reference for expected ownership/refcount behavior when request pads are created/released.
  - `test_sender_eos` is the main behavior contract for RTCP control-plane correctness on stream termination.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpbin_buffer_list.c`

- **Purpose**
  - Verifies `rtpbin`/`rtpsession` correctly processes RTP via `GstBufferList` (not just single-buffer chain), preserving packet integrity and handling RTP session-manager sequence rules.
- **Important symbols/config**
  - `TEST_CAPS` fixed RTP caps baseline.
  - Packet constructors: `create_rtp_packet_buffer()`, `create_rtp_buffer_fields()`, and scenario-specific list builders.
  - Validators: `check_header/payload/seqnum/timestamp`, `sink_chain_list_*`.
  - Scenario coverage: probation fail, permissible gaps, wraparound, large-jump discard/recovery, reorder/dup, mixed timestamps, muxed RTCP, muxed invalid packet.
  - Stats helpers: `get_source_stats()`, `get_session_source_stats()`.
- **Dependencies**
  - `gstcheck`, RTP/RTCP APIs, deprecated-ish `GValueArray`-based stats extraction from session stats struct.
- **Integration role**
  - Regression net for high-throughput/network-stack style list batching and mixed-content lists.
- **Risks / fragile points**
  - Header checks intentionally ignore mutable SSRC bytes; still sensitive to lower-level header rewrite policy changes.
  - Stats schema assumptions (`source-stats` shape, sender selection) can break with internal stats evolution.
- **Study notes**
  - Distinguishes session admission/probation behavior from downstream jitter filtering responsibility, which clarifies where packet acceptance vs reordering is enforced.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpcollision.c`

- **Purpose**
  - Validates SSRC collision handling in `rtpsession`: master stream collision and RTX stream collision behavior.
- **Important symbols/config**
  - `create_rtcp_app()` crafts RTCP RR+APP with `GstNetAddressMeta` to simulate same-SSRC/different-address collisions.
  - Probe callbacks:
    - `rtpsession_sinkpad_probe` triggers repeated collisions and tracks SSRC changes.
    - `rtpsession_sinkpad_probe2` targets RTX collision path while requesting retransmissions.
  - `test_master_ssrc_collision`: expects multiple SSRC switches (`nb_ssrc_changes == 4` for 5 buffers).
  - `test_rtx_ssrc_collision`: expects RTX SSRC changes, master SSRC stable.
- **Dependencies**
  - `gstcheck`, RTP/RTCP APIs, net address meta, manual pad wiring for RTCP side-channel.
- **Integration role**
  - Protects collision-recovery semantics critical for RTP correctness in real network ambiguity cases.
- **Risks / fragile points**
  - Uses synthetic collision injection timing tied to probe invocation order; behavioral changes in packet scheduling could affect determinism.
  - Comment notes post-collision RTCP processing nuance (“ignores non-BYE”), indicating subtle state behavior.
- **Study notes**
  - Useful for understanding distinction between main SSRC ownership and RTX SSRC ownership under collision.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpfunnel.c`

- **Purpose**
  - Tests `rtpfunnel` multiplexing semantics: upstream event demux by SSRC, caps sanitization, sticky-event handling, TWCC extension negotiation/remapping, flush, and stress behavior.
- **Important symbols/config**
  - SSRC event routing: `rtpfunnel_ssrc_demuxing`, property `forward-unknown-ssrc`.
  - Caps behavior tests:
    - downstream caps must not leak input `ssrc`.
    - `common-ts-offset` should surface as `timestamp-offset`.
  - TWCC tests:
    - extmap consistency across sink pads (`TWCC_EXTMAP_STR`).
    - passthrough with single stream.
    - remapped continuous sequence when muxing multiple streams.
  - `rtpfunnel_custom_sticky` ensures per-input sticky custom events are restored when source switches.
  - `rtpfunnel_stress` exercises concurrent state change / push / request pad threads.
- **Dependencies**
  - `gstharness`, RTP buffer API, stress helpers in harness/check framework.
- **Integration role**
  - Defines behavioral contracts for multi-SSRC aggregation before transport, especially control event routing and TWCC interoperability.
- **Risks / fragile points**
  - Stress test filters specific warning logs; future warning-text changes may affect test stability.
  - TWCC mux tests assume specific remap initialization/continuity behavior.
- **Study notes**
  - The TWCC suite clearly separates “caps negotiation constraints” from “packet-level extension rewriting behavior,” which is valuable when debugging congestion-control issues.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtph261.c`

- **Purpose**
  - Focused regression test for `rtph261depay` handling of invalid/empty payload edge case.
- **Important symbols/config**
  - `GstRtpH261PayHeader` bitfield definition (endianness-dependent).
  - `create_h261_payload()` crafts payload with configurable `sbit/ebit` and optional PSC.
  - `test_h263depay_empty_payload` (name typo; actually H261 file) sends valid start then header-only packet and expects no output frame.
- **Dependencies**
  - `gstharness`, RTP buffer API.
- **Integration role**
  - Narrow safety test preventing accidental emission/crash on malformed trailing fragment.
- **Risks / fragile points**
  - Bitfield structs can be compiler/layout-sensitive; test mostly uses generated bytes, but header modeling still has portability caveats.
- **Study notes**
  - Despite typo in test name, intent is clear: depayloader must drop invalid empty payload and keep frame assembly consistent.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtph263.c`

- **Purpose**
  - H263/H263P pay/depay robustness tests: undersized packet handling, fragmented-memory input correctness, empty-frame suppression, non-fixed caps acceptance, and large-frame payloader stability.
- **Important symbols/config**
  - `RTP_H263_CAPS_STR`, `H263P_RTP_CAPS_STR`.
  - `create_rtp_buffer()` utility.
  - Start-packet-too-small tests for Mode A/B/C ensure drop-no-crash.
  - `test_h263pay_mode_b_snow` uses real encoding path (`avenc_h263`) to stress payloading.
  - `rtph263pdepay_fragmented_memory_non_writable_buffer*` verify correctness when RTP payload access may require copy.
  - `test_h263ppay_non_fixed_caps` validates payloader behavior with non-fixed downstream caps.
- **Dependencies**
  - Harness/check RTP APIs; optional `avenc_h263`.
- **Integration role**
  - Regression protection for memory-fragmentation and malformed-input paths common in real RTP ingestion.
- **Risks / fragile points**
  - Optional-encoder gating can reduce coverage in minimal CI environments.
  - Crafted packets are concise repros; may not represent broader stream-level issues.
- **Study notes**
  - Good file for understanding depayloader expectations around PLEN/P bits and frame assembly boundaries.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtph264.c`

- **Purpose**
  - Extensive RTP H264 pay/depay suite covering allocator negotiation, AU assembly/flush rules, FU-A/STAP handling, marker semantics, aggregation modes, AVC/byte-stream parsing, and delta-unit flags.
- **Important symbols/config**
  - Custom allocator stack:
    - `CustomSysmem`, `CustomSysmemAllocator`, `CMemAppSink`.
    - `test_rtph264depay_with_downstream_allocator` ensures depay output uses downstream-proposed allocator.
  - Depay tests:
    - EOS flush behavior (`test_rtph264depay_eos`),
    - RTP marker -> output marker flag propagation,
    - FU-A reassembly and missing-start resilience,
    - STAP-A marker handling.
  - Pay tests:
    - ignore reserved NAL types 24–27 in input,
    - timestamp/marker correctness with multiple slices/AUs,
    - aggregation modes (`none`, `zero-latency`, `max-stap`) including EOS/discont/PTS-change boundaries,
    - AVC path (`codec_data`) including multi-memory and incomplete-NAL handling,
    - config-interval + two-slice buffer behavior,
    - `GST_BUFFER_FLAG_DELTA_UNIT` behavior for fragmented output lists.
- **Dependencies**
  - `gstcheck`, `gstapp`, RTP buffer API, local test file `h264.rtp` via `GST_TEST_FILES_PATH`.
- **Integration role**
  - Core behavior contract for one of the most used RTP payloaders/depayloaders; covers both API-level negotiation and packetization correctness.
- **Risks / fragile points**
  - Custom allocator implements map/unmap only; copy/share/span intentionally unimplemented (`g_return_val_if_reached`), so tests assume no such paths are exercised.
  - Many asserts depend on exact packet sizes/ordering under specific aggregation strategies; implementation refactors can trigger expected-value churn.
- **Study notes**
  - Best file to study interplay between input framing (`alignment=nal|au`, `stream-format=byte-stream|avc`) and RTP packetization strategy.
  - Aggregation tests provide concrete expected sizing formulas (RTP header + STAP headers + NAL payload lengths), useful for debugging MTU/packing issues.

