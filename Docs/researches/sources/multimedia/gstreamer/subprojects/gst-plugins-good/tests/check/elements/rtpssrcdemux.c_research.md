# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpssrcdemux.c

Source group: `group-025065-c38aa03294d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpptdemux.c`

- **Purpose:** Unit-tests `rtpptdemux` caps behavior when a new payload-type pad is created, validating how output caps are derived from sink caps vs `request-pt-map` signal.
- **Important symbols/config:**
  - `new_payload_type()` attaches dynamically-created src pad to harness.
  - `request_pt_map()` returns caps from test-provided string.
  - `test_rtpptdemux_srccaps_from_sinkcaps_base()` and `..._from_signal_base()` are shared test helpers.
- **Dependencies:** `gstcheck`, `gstharness`, `gstrtpbuffer`, core `gst`; relies on element signals `new-payload-type` and `request-pt-map`.
- **Integration role:** Guards negotiation correctness for RTP demux in pipelines where PT mapping may come from upstream caps or runtime signaling.
- **Risks covered:** Missing/propagated `ssrc` field handling, default `payload=(int)0` insertion, and precedence of signaled caps fields.
- **Study notes:** Minimal but high-value negotiation tests; no packet-content validation, only caps/resulting pad state.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpred.c`

- **Purpose:** Comprehensive encode/decode tests for RTP RED (`rtpredenc`/`rtpreddec`), including passthrough, main/redundant block parsing, invalid payload handling, timestamp/length edge conditions, and TWCC extension preservation.
- **Important symbols/config:**
  - Constants/macros: `PT_RED`, `PT_MEDIA`, `TIMESTAMP_*`, `GST_RTP_RED_ENC_CAPS_STR`, checks for stats/caps/events.
  - `_new_rtp_buffer()` constructs controllable RTP packets.
  - Encoder properties heavily exercised: `pt`, `distance`, `allow-no-red-blocks`.
- **Dependencies:** `gstharness`, `gstcheck`, RTP buffer APIs (`gst_rtp_buffer_*`), raw payload byte-level RED framing.
- **Integration role:** Ensures RED interop invariants for RTP resiliency: correct fallback behavior, correct reconstruction of lost packets, and correct stats (`sent`/`received`) tracking.
- **Risks covered:** Malformed RED headers, impossible redundant reconstruction, timestamp wrap/negative/too-large deltas, oversized redundant payloads, and caps/event churn.
- **Study notes:** Good reference for RED wire-format expectations in tests (header bytes, TS offset semantics, length bounds).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtprtx.c`

- **Purpose:** End-to-end tests for retransmission elements: `rtprtxsend`, `rtprtxreceive`, and `rtprtxqueue`; validates RTX mapping, request flow, retention policies, packet-loss recovery, multi-sender behavior, and RTP header-extension handling.
- **Important symbols/config:**
  - Helper macros `verify_buf`, `pull_and_verify`, `push_pull_and_verify`.
  - `create_rtx_event()` emits `GstRTPRetransmissionRequest`.
  - Mapping structures: `application/x-rtp-pt-map`, `...-ssrc-map`, `...-clock-rate-map`.
  - Retention tests use `max-size-packets` and `max-size-time`.
- **Dependencies:** `gstcheck`, `gstharness`, RTP API, upstream custom events, header-extension APIs (`GstRTPHeaderExtension`).
- **Integration role:** Confirms retransmission correctness both locally and across chained sender/receiver harnesses, matching real RTP repair workflows.
- **Risks covered:** Enable/disable transitions, empty RTX packets, queue/task lifecycle, packet-loss patterns, sequence/timestamp wrap effects, and extension copy/translation (`transport-cc`, RID/repaired RID).
- **Study notes:** Strong behavioral specification for RTX control-plane + data-plane coupling, especially with mixed/multi-SSRC senders.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpsession.c`

- **Purpose:** Large system-level test suite for `rtpsession` covering RTCP generation/parsing, source lifecycle/collision logic, feedback mechanisms (PLI/FIR/NACK), SDES updates, probation/rate stats, race conditions, and extensive TWCC encode/decode behavior.
- **Important symbols/config:**
  - `SessionHarness` abstraction encapsulates three harness paths: send RTP, recv RTP, recv RTCP/send RTCP.
  - Core helpers: `session_harness_produce_rtcp()`, clock control via `GstTestClock`, force-key-unit and retransmission request emitters.
  - TWCC utilities/macros (`twcc_push_packets`, `twcc_verify_fci`, packet/event/stat verifiers) plus many crafted expected FCI byte arrays.
  - Uses `internal-session` object properties/signals (`internal-ssrc`, `favor-new`, `twcc-feedback-interval`, `on-sending-nacks`, `on-ssrc-collision`, etc.).
- **Dependencies:** `gstcheck`, `gstharness`, `gsttestclock`, RTP/RTCP buffer APIs, `gstnetaddressmeta`, `gstvideo` key-unit event helpers, GLib threading/sync primitives.
- **Integration role:** Acts as behavioral contract for RTP session manager internals used by higher-level components (e.g., `rtpbin`) across timing-sensitive and concurrent scenarios.
- **Risks covered:**
  - RTCP report composition correctness (RR/SR/RB/SDES/BYE/APP/FB).
  - Deadlocks and callback reentrancy.
  - SSRC collision/third-party collision handling policy.
  - NACK packing/surplus/late logic under RTCP budget constraints.
  - TWCC robustness: gaps, wraps, reordering, negative deltas, marker-driven feedback splitting, bad feedback packets, and reference-time wrap semantics.
- **Study notes:** This file is effectively a protocol compliance + regression suite; byte-level expected TWCC FCI vectors are key for understanding intended encoding decisions.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpssrcdemux.c`

- **Purpose:** Tests `rtpssrcdemux` dynamic pad creation/routing for RTP+RTCP by SSRC, event forwarding semantics, locking behavior, stream limits, malformed packet tolerance, and simultaneous RTP/RTCP arrival races.
- **Important symbols/config:**
  - `TestContext` with harnesses for sink/source pads.
  - Pad callbacks: `rtpssrcdemux_pad_added`, `new_ssrc_pad_found`, `new_rtcp_ssrc_pad_found`.
  - Properties/signals: `max-streams`, `new-ssrc-pad`, standard `pad_added`.
- **Dependencies:** RTP/RTCP buffer APIs, `gstcheck`, `gstharness`, optional Valgrind macro path for stress loop count.
- **Integration role:** Protects demux behavior relied on by RTP session/pipeline fan-out where per-SSRC pad management and RTP/RTCP pairing must be stable.
- **Risks covered:** Deadlocks on out-of-band events during pad creation, incorrect event forwarding between RTP/RTCP branches, over-creation beyond `max-streams`, invalid packet crash/regression, and RTP-vs-RTCP simultaneous creation races.
- **Study notes:** Good source for understanding demux pad naming conventions (`src_%u`, `rtcp_src_%u`) and assumptions downstream components make about paired pad lifecycle.

