# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtphdrextclientaudiolevel.c

Source group: `group-025064-765f16edd271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtph265.c`
- **Purpose**: End-to-end and harness-level tests for `rtph265pay`/`rtph265depay` behavior: allocator negotiation, AU/marker semantics, aggregation modes, timestamp mapping, fragmentation, and delta-unit propagation.
- **Important symbols/config**: custom allocator stack (`CustomSysmem`, `CustomSysmemAllocator`, `CMemAppSink`), `ALLOCATOR_CUSTOM_SYSMEM`, static RTP/H265 sample arrays, helper wrappers (`wrap_static_buffer_with_pts`), aggregate modes (`none`, `zero-latency`, `max`), `timestamp-offset`, `config-interval`.
- **Dependencies**: `gst/check`, `gstharness`, `appsrc/appsink`, RTP/H265 types (`gstrtph265types.h`), external test fixture file `h265.rtp`.
- **Integration role**: Validates pay/depay contract details critical for interoperability with RFC7798 expectations and downstream memory negotiation.
- **Risks/edge cases covered**: EOS flushing behavior, marker↔flag mapping, AU completion gating, AP NAL header correctness (F/LayerId/TID), discont + timestamp changes, multi-memory NAL handling.
- **Study notes**: Strong regression suite for packetization correctness. Custom memory API intentionally leaves copy/share/span unimplemented (safe for this targeted allocator-path test only).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtphdrext-colorspace.c`
- **Purpose**: Tests RTP colorspace header extension round-trip through VP8 pay/depay pipelines.
- **Important symbols/config**: `EXTMAP_ID=9`, expected colorimetry/chroma/HDR structs (`GstVideoMasteringDisplayInfo`, `GstVideoContentLightLevel`), tests for one-byte vs two-byte extension forms.
- **Dependencies**: `gstharness`, video color/HDR APIs, `gstrtphdrext-colorspace.h`, elements `rtpvp8pay` and `rtpvp8depay`.
- **Integration role**: Ensures sender caps metadata is serialized into RTP header extensions and reconstructed into depayloader src caps; verifies extmap advertisement in RTP caps.
- **Risks/edge cases covered**: Distinguishes no-HDR (one-byte form) vs HDR metadata (two-byte form), and checks both metadata fidelity and signaling presence.
- **Study notes**: Good template for validating RTP header extension lifecycle: extension registration, extmap negotiation, payload transit, and cap restoration.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtphdrextclientaudiolevel.c`
- **Purpose**: Unit tests for RFC6464 client audio level RTP header extension implementation and SDP attribute handling.
- **Important symbols/config**: URN `urn:ietf:params:rtp-hdrext:ssrc-audio-level`, SDP variants (`vad=on/off/invalid`), helper `create_caps()` and `check_caps()`.
- **Dependencies**: RTP header extension API, SDP parser (`gstsdpmessage`), `GstAudioLevelMeta`, harness pipelines with `rtpL16pay/depay`.
- **Integration role**: Confirms extension property↔SDP mapping, one-byte/two-byte serialization/deserialization, and metadata propagation through pay/depay.
- **Risks/edge cases covered**: Default VAD behavior, invalid attribute rejection, no-meta writes producing zero bytes, direct RTP payload inspection via one-byte header API.
- **Study notes**: Useful reference for extension conformance testing: capability flags, max-size checks, write/read symmetry, and application-level meta round-trip.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtphdrextsdes.c`
- **Purpose**: Tests SDES RTP header extensions for MID (RFC8843), RID and repaired RID (RFC8852).
- **Important symbols/config**: URNs for MID/RID/repaired-RID, `read_write_extension()` helper, alphanumeric validation constant.
- **Dependencies**: RTP header extension base APIs, GObject notify signals, caps attribute conversion functions.
- **Integration role**: Validates property encoding/decoding, notify behavior on value transitions, one-byte/two-byte mode support, and caps exposure (`a-mid`).
- **Risks/edge cases covered**: invalid ASCII boundary chars, long values forcing two-byte mode, repeated reads not re-notifying, null property writes producing empty extension.
- **Study notes**: Emphasizes strict value sanitation and signaling correctness, not just payload bytes.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpjitterbuffer.c`
- **Purpose**: Large behavioral/regression suite for `rtpjitterbuffer`: reorder, loss detection, retransmission timing, stats accounting, skew handling, gap handling, drop messaging, and RTCP SR timestamp meta.
- **Important symbols/config**: deterministic buffer generators (`generate_test_buffer_full`), `construct_deterministic_initial_state()`, event verifiers (`verify_lost_event`, `verify_rtx_event`), stats validator (`verify_jb_stats`), many timing constants (`TEST_BUF_DURATION`, retry periods, latency).
- **Dependencies**: `gstharness`, `gsttestclock`, RTP/RTCP buffer APIs, check framework global queues/events.
- **Integration role**: Defines expected semantics for core realtime behavior under challenging network patterns; protects timing/state-machine logic from regressions.
- **Risks/edge cases covered**: large sequence/time gaps, backward RTP timestamps (B-frame-like), zero-timestamp streams, RTX duplicate/original distinctions, stall scenarios, drop message throttling, ts-offset deadline rescheduling, queue fill/perf behavior.
- **Study notes**: Central file for understanding jitterbuffer policy decisions. Many assertions rely on exact timer ordering; fragile to internal scheduling changes but excellent for conformance.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpjpeg.c`
- **Purpose**: Verifies `rtpjpegpay` correctness when JPEG input is in one memory block vs split across multiple memory slices.
- **Important symbols/config**: reference SHA1 (`rtp_jpeg_frame_sha1`), static 1x1 JPEG byte arrays (`s1..s5`), RFC2435 header checks (fragment offset/type/width/height).
- **Dependencies**: `gstharness`, RTP buffer mapping, checksum API.
- **Integration role**: Guards against memory-slice parsing bugs in payloader input handling and ensures stable packet payload construction.
- **Risks/edge cases covered**: multi-memory append assembly, extraction of quant/header bytes from later slices, marker bit set on completed frame.
- **Study notes**: Strong deterministic payload validation via SHA1 and explicit header byte checks.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpmux.c`
- **Purpose**: Tests `rtpmux` and `rtpdtmfmux` muxing behavior, caps/query/event negotiation, sequence/timestamp/ssrc rewriting rules, and priority-lock path.
- **Important symbols/config**: `test_basic()` harness with custom query/event functions, SSRC/TS precedence tests (property vs upstream caps vs downstream caps), dynamic downstream caps via `capsfilter`.
- **Dependencies**: check pads API, harness API, RTP buffer helpers.
- **Integration role**: Ensures mux output consistency and deterministic precedence rules required for multi-source RTP aggregation.
- **Risks/edge cases covered**: negotiation failures when downstream restricts SSRC, property persistence across state changes, caps query stripping of downstream-specific fields (`timestamp-offset`, `ssrc`).
- **Study notes**: Good map of practical policy hierarchy: property > downstream constraints (with negotiation implications) > upstream defaults.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtpopus.c`
- **Purpose**: Validates `rtpopuspay`/`rtpopusdepay` basic dataflow plus multichannel Opus signaling conversion between RTP caps and Opus caps.
- **Important symbols/config**: static `opus_data`, multichannel mapping expectations (`stream-count`, `coupled-count`, `channel-mapping`), getcaps behavior under OPUS vs MULTIOPUS and `stereo` hints.
- **Dependencies**: harness pipelines, RTP buffer API, caps/structure inspection.
- **Integration role**: Protects interoperability for mono/stereo and multistream Opus SDP-style parameters across pay/depay boundary.
- **Risks/edge cases covered**: channel mapping array/string translation, mixed downstream capability sets, structure-order assumptions in getcaps checks.
- **Study notes**: Useful for understanding capability negotiation strategy in payloader when multiple encoding-names are offered.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rtppassthrough.c`
- **Purpose**: Tests RTP passthrough payloader behavior in a KLV RTP chain.
- **Important symbols/config**: pipeline `rtpklvpay ! rtppassthroughpay ! rtpklvdepay`, property checks (`pt`), stats struct extraction (`ssrc`), payload type override.
- **Dependencies**: harness, RTP buffer mapping, KLV pay/depay elements.
- **Integration role**: Ensures passthrough element forwards packets correctly while exposing/overriding selected RTP header properties.
- **Risks/edge cases covered**: preserving end-to-end payload integrity, reading runtime stats, explicit PT override correctness.
- **Study notes**: Small but focused coverage; validates both transparent mode and configured header mutation path.

