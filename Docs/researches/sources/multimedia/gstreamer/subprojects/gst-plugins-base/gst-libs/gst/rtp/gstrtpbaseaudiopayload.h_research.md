# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbaseaudiopayload.h

Source group: `group-024769-ea94cdc1d33d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/README`
- **Purpose**: High-level orientation for RTP support in `gst-libs/gst/rtp`: RTP buffer helpers, and base classes for payloaders/depayloaders.
- **Important symbols/config**: Mentions `gst_rtp_buffer_new_allocate*`, `gst_rtp_buffer_new_take_data`, `gst_rtp_buffer_get_*` / `set_*`, plus base classes `GstBaseRTPPayload`, `GstBaseRTPAudioPayload`, `GstBaseRTPDepayload`.
- **Dependencies**: Conceptually tied to RFC 3550 semantics and GStreamer `GstBuffer`/caps flow (`application/x-rtp` / RTCP side similarly).
- **Integration role**: Serves as usage bridge between protocol-level RTP packet structure and GStreamer element subclassing patterns.
- **Risks**: Contains at least one TODO/questionable note about `gst_rtp_buffer_new_take_data()` behavior; documentation may lag implementation details.
- **Study notes**: Use this as map, but verify exact behavior in `.c/.h` APIs before relying on comments.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtcpbuffer.c`
- **Purpose**: Core RTCP parsing/construction utility implementation over `GstBuffer`, including compound packet traversal and typed helpers (SR/RR/SDES/BYE/APP/FB/XR).
- **Important symbols/config**:
  - Buffer lifecycle: `gst_rtcp_buffer_new*`, `map/unmap`, `validate*`.
  - Packet traversal/editing: `gst_rtcp_buffer_get_first_packet`, `gst_rtcp_packet_move_to_next`, `gst_rtcp_buffer_add_packet`, `gst_rtcp_packet_remove`.
  - Per-type accessors/mutators for SR/RR/SDES/BYE/FB/APP/XR.
  - Time conversion: `gst_rtcp_ntp_to_unix`, `gst_rtcp_unix_to_ntp`.
  - Validation masks rely on header constants from `gstrtcpbuffer.h`.
- **Dependencies**: GLib memory/utils (`g_memdup2`, `g_return_*`), GStreamer buffer map/resize APIs, endian helpers (`GST_READ/WRITE_UINT*`), RTP/RTCP enums/macros.
- **Integration role**: Low-level substrate used by RTP/RTCP elements to safely read/write control-plane packets without custom bit parsing in each plugin.
- **Risks**:
  - Many direct offset calculations; correctness depends on strict precondition checks and validated lengths.
  - Mixed read/write map guard quality; notable inconsistency: `gst_rtcp_packet_fb_set_sender_ssrc()` writes but asserts `GST_MAP_READ`.
  - `gst_rtcp_packet_set_rb()` is explicitly unimplemented.
  - Caller can still misuse APIs by skipping `validate`/wrong packet type.
- **Study notes**:
  - Read in layers: generic packet traversal first, then per-type helpers.
  - Track “length in 32-bit words minus one” carefully; many calculations hinge on this encoding.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtcpbuffer.h`
- **Purpose**: Public RTCP API contract and protocol constants/types.
- **Important symbols/config**:
  - Enums: `GstRTCPType`, `GstRTCPFBType`, `GstRTCPSDESType`, `GstRTCPXRType`.
  - Limits: `GST_RTCP_MAX_RB_COUNT`, `GST_RTCP_MAX_SDES_ITEM_COUNT`, `GST_RTCP_MAX_BYE_SSRC_COUNT`, `GST_RTCP_MAX_SDES`.
  - Validation constants: `GST_RTCP_VALID_MASK`, `GST_RTCP_REDUCED_SIZE_VALID_MASK`, `GST_RTCP_VALID_VALUE`.
  - Data structs: `GstRTCPBuffer`, `GstRTCPPacket`.
- **Dependencies**: `gst/gst.h`, RTP prelude export macros; pairs with implementation in `gstrtcpbuffer.c`.
- **Integration role**: Stable-ish ABI surface for plugin authors and internal RTP stack users.
- **Risks**:
  - Header documents broad surface; not all methods are symmetric in implementation quality.
  - “API not yet declared stable” note in implementation docs implies compatibility caution.
- **Study notes**: Treat this as index for capability discovery, then validate behavior in `.c` before building advanced packet editing logic.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbaseaudiopayload.c`
- **Purpose**: Base class implementation for constant-bitrate audio RTP payloaders (frame-based and sample-based), including packet sizing, timestamping, and adapter buffering.
- **Important symbols/config**:
  - Mode setup: `gst_rtp_base_audio_payload_set_frame_based()` / `set_sample_based()`.
  - Codec options: `set_frame_options()`, `set_sample_options()`, `set_samplebits_options()`.
  - Packetization path: `handle_buffer()`, `flush()`, `push()` / `push_buffer()`.
  - Length policy: `get_lengths()` combines MTU, `min-ptime`, `max-ptime`, `ptime`, `ptime-multiple`, alignment.
  - Metadata/timestamps: `gst_rtp_base_audio_payload_set_meta()`.
- **Dependencies**: `GstRTPBasePayload`, `GstAdapter`, `gstrtpbuffer`, buffer meta transform APIs, audio-related utilities.
- **Integration role**: Common engine used by codec-specific payloader subclasses (e.g., iLBC, PCMU) so child elements mostly provide codec geometry and caps.
- **Risks**:
  - `buffer-list` property is effectively disabled (`set_property` forces `FALSE`).
  - Buffer-list branch appears incomplete (`len` taken from a new empty list; “not implemented” warning path).
  - Sample-bits normalization logic (doubling until divisible by 8) is unusual and can inflate `fragment_size` for non-byte-aligned inputs.
  - Misconfiguration by subclass (missing mode/options) triggers runtime `NOT_IMPLEMENTED` stream error.
- **Study notes**:
  - Key mental model: adapter accumulates bytes, base class emits aligned packets constrained by MTU/ptime.
  - For debugging packet cadence, inspect `offset`, `last_timestamp`, and computed align/min/max payload lengths.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbaseaudiopayload.h`
- **Purpose**: Public API and object layout for `GstRTPBaseAudioPayload`.
- **Important symbols/config**:
  - Struct fields exposed to subclasses: `frame_size`, `frame_duration`, `sample_size`.
  - Configuration/push APIs mirroring `.c` implementation.
  - Inheritance from `GstRTPBasePayload`.
- **Dependencies**: `gstrtpbasepayload.h`, `gstadapter.h`, core GObject/GStreamer type system.
- **Integration role**: Subclass author contract for implementing concrete audio RTP payloaders with minimal custom packetization code.
- **Risks**:
  - Exposed public fields require careful lifecycle/config sequencing by subclass.
  - Misuse of mode/setup APIs can leave conversion callbacks unset.
- **Study notes**: Use this header to understand required subclass init calls and available helper methods before reading codec-specific payloaders.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbasedepayload.c`
- **Purpose**: Abstract RTP depayloader base implementation handling negotiation, seqnum continuity, timestamp propagation, packet-loss handling, source meta, and RTP header extension processing.
- **Important symbols/config**:
  - Core ingestion: `chain`, `chain_list`, `handle_buffer`.
  - Negotiation/event path: `setcaps`, `handle_event`, `create_segment_event`.
  - Push path: `gst_rtp_base_depayload_push`, `_push_list`, header-setting helpers.
  - Header extensions: signals `request-extension`, `add-extension`, `clear-extensions`; per-packet parsing and optional aggregation (`hdrext_aggregate`).
  - Reliability knobs: `max-reorder`, packet-loss default GAP event conversion.
  - Stats property: `application/x-rtp-depayload-stats`.
- **Dependencies**: `gstrtpbuffer`, `gstrtpmeta`, `gstrtphdrext`, GstPad/GstEvent/GstCaps APIs, `GPtrArray`.
- **Integration role**: Central base class for all RTP depayloaders; subclasses mainly implement `set_caps` and `process` or `process_rtp_packet`.
- **Risks**:
  - Stateful sequence/discontinuity logic is subtle; wrong subclass assumptions can cause drops or timestamp drift.
  - Header extension aggregation requires subclasses to correctly call `dropped()`, `delayed()`, `flush()` when reordering/aggregating output.
  - Caps-driven extension autoload can fail if URIs/IDs are malformed or unsupported.
- **Study notes**:
  - Learn lifecycle by following one packet: caps negotiation -> seq check -> subclass processing -> `set_headers()` -> push.
  - For multi-packet frame assembly depayloaders, understand new 1.24 aggregate-hdrext contract first.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbasedepayload.h`
- **Purpose**: Public class definition and extension points for RTP depayloaders.
- **Important symbols/config**:
  - Virtuals: `set_caps`, `process`, `process_rtp_packet`, `packet_lost`, `handle_event`.
  - Public helpers: push APIs, source-info toggle, header-extension aggregation control, `dropped/delayed/flush` hooks.
  - Core fields: `clock_rate`, pads, segment state.
- **Dependencies**: `gst/gst.h`, `gstrtpbuffer.h`; implemented by `gstrtpbasedepayload.c`.
- **Integration role**: Subclass contract balancing mandatory packet processing with base-managed transport concerns.
- **Risks**:
  - Subclass must set `clock_rate` and implement at least one processing virtual.
  - Incorrect use of aggregate header extension helper APIs can mis-associate extension metadata with output buffers.
- **Study notes**: Treat this header as the depayloader “rules of engagement”; combine with `.c` behavior to implement robust codec-specific depayload logic.

