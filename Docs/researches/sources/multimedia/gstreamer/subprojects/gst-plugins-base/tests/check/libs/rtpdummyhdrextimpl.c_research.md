# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtpdummyhdrextimpl.c

Source group: `group-024841-28436f21f758`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtp.c`

- **Purpose**: Large conformance/regression suite for low-level RTP/RTCP helpers (`gstrtpbuffer`, `gstrtcpbuffer`, header extensions, XR blocks, validation paths, timestamp math).
- **Important symbols/config**:
  - `RTP_HEADER_LEN` baseline size checks.
  - Core tests: `test_rtp_buffer*`, `test_rtcp_buffer*`, `test_rtp_ntp*`, `test_ext_timestamp*`, `test_sdes_parsing_out_of_bounds`.
  - Helper builders: `create_feedback_buffer()`, `create_remb_buffer()`, `add_transport_wide_cc()`, `add_remb()`, `add_rtcp_packet()`.
- **Dependencies**: `gst/check/gstcheck.h`, `gst/rtp/gstrtpbuffer.h`, `gst/rtp/gstrtphdrext.h`, `gst/rtp/gstrtcpbuffer.h`, GLib memory/util macros.
- **Integration role**: Validates the ABI/behavior contract consumed by RTP pay/depay elements and other plugins; catches malformed packet handling, boundary checks, and extension encoding/decoding regressions.
- **Risks / weak spots**:
  - Heavy use of hard-coded packet bytes can become brittle when parser semantics evolve.
  - `#if 0` blocks leave buffer-list RTP paths untested in active CI.
  - Test helper writes via internal `packet->rtcp->map.data + packet->offset`, tightly coupled to internal RTCP packet layout.
- **Study notes**:
  - This file is the best map of expected RTP/RTCP edge-case semantics in GStreamer (padding, wraparound, reduced-size RTCP, XR parsing, extension shrink/expand behavior).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtpbasedepayload.c`

- **Purpose**: Behavioral tests for `GstRTPBaseDepayload` using a custom dummy depayloader class.
- **Important symbols/config**:
  - Dummy type: `GstRtpDummyDepay` with configurable `push_method` and aggregation behavior.
  - Key helpers: `create_depayloader()`, `push_rtp_buffer_full()`, `packet_lost()`, `reconfigure_caps()`, `flush_pipeline()`.
  - Validates sequence gaps/reordering, negotiation failures, gap-event emission, caps-driven segment changes, source meta propagation, extension request/add/clear flows.
- **Dependencies**: `gstcheck`, `gstharness`, RTP base classes, and inlined shared extension test impl (`rtpdummyhdrextimpl.c`).
- **Integration role**: Verifies depayloader base-class policy decisions (discont marking, event ordering, extension plumbing) independent of codec-specific depayloaders.
- **Risks / weak spots**:
  - Uses global `events`/`buffers` test state; ordering assumptions can hide flaky interactions.
  - Logging loops use `gst_buffer_get_memory(buf, 0)` repeatedly (likely intended index variable), so memory-layout debug coverage is weaker than it appears.
- **Study notes**:
  - Good reference for expected downstream event ordering under flush/reconfigure/loss scenarios and for extension aggregation semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtpbasepayload.c`

- **Purpose**: Behavioral/property tests for `GstRTPBasePayload` via a dummy payloader.
- **Important symbols/config**:
  - Dummy type: `GstRtpDummyPay`; `handle_buffer()` chooses `push` vs `push_list` based on `BUFFER_BEFORE_LIST`.
  - Property-focused tests cover `mtu`, `pt`, `ssrc`, `timestamp-offset`, `seqnum-offset`, `perfect-rtptime`, `max-ptime`, `min-ptime`, `ptime-multiple`, `stats`, `source-info`.
  - Extension tests cover add/clear/multiple/request/caps serialization and extension-data sizing.
- **Dependencies**: `gstcheck`, `gstharness`, RTP base payload API, shared dummy extension implementation.
- **Integration role**: Defines expected base payloader behavior that concrete RTP payloaders inherit (timing progression, caps propagation, collision handling, source meta -> CSRC mapping).
- **Risks / weak spots**:
  - Strong dependence on state transitions (`NULL`/`PLAYING`) for property application; regressions may be hidden if lifecycle behavior changes.
  - Many assertions depend on implicit initial event/caps behavior and fixed clock-rate assumptions.
- **Study notes**:
  - This is the canonical test reference for “property takes effect when” semantics in RTP payloaders.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtpdummyhdrextimpl.c`

- **Purpose**: Shared dummy `GstRTPHeaderExtension` implementation used by payload/depayload/header-extension tests.
- **Important symbols/config**:
  - Type: `GstRTPDummyHdrExt`, URI `DUMMY_HDR_EXT_URI`.
  - Counters: `read_count`, `write_count`, `set_attributes_count`, `caps_field_value`.
  - `TEST_DATA_BYTE` (`0x9d`) written/read for validation.
  - Every 5th read requests non-RTP src caps update (`wants_update_non_rtp_src_caps`).
- **Dependencies**: `gst/rtp/rtp.h`, GObject type system, RTP header extension virtuals.
- **Integration role**: Deterministic probe object for verifying extension registration, negotiation, read/write callbacks, and caps mutation hooks.
- **Risks / weak spots**:
  - Test-only semantics (single byte payload, periodic caps bump) are synthetic and not protocol-realistic.
- **Study notes**:
  - Central utility for cross-file extension tests; changing behavior here affects multiple suites.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtphdrext.c`

- **Purpose**: Focused unit tests for generic RTP header-extension API surface.
- **Important symbols/config**:
  - `rtp_header_ext_write`: max-size/write/read cycle and counter checks.
  - `rtp_header_ext_create_from_uri`: factory registration + URI instantiation path.
  - `rtp_header_ext_caps_with_attributes`: extmap attribute/direction round-trip via caps.
- **Dependencies**: RTP extension API + shared dummy extension implementation.
- **Integration role**: Verifies plugin registry + URI mapping + caps attribute plumbing used by both payloaders and depayloaders.
- **Risks / weak spots**:
  - Relies on temporary factory registration/removal; test-order pollution is possible if cleanup changes.
- **Study notes**:
  - Best concise entry point for understanding extmap direction/attributes handling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtpmeta.c`

- **Purpose**: Unit tests for `GstRTPSourceMeta` source bookkeeping (SSRC/CSRC).
- **Important symbols/config**:
  - `test_rtp_source_meta_set_get_sources`: set/unset SSRC, append CSRC, source count.
  - `test_rtp_source_meta_set_get_max_sources`: cap behavior at 15 sources for RTP header compatibility.
- **Dependencies**: `gst/rtp/rtp.h`, gst-check.
- **Integration role**: Guards metadata contract used by base payload/depayload `source-info` features.
- **Risks / weak spots**:
  - Limited to count/cap behavior; does not cover downstream serialization effects directly.
- **Study notes**:
  - Complements `source-info` tests in base payload/depayload suites by validating meta primitive operations.

