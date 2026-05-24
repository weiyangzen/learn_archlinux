# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstreamdepay.h

Source group: `group-025012-662222c9c1fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmupay.h`
- **Purpose:** Declares `GstRtpPcmuPay`, a minimal G.711 PCMU RTP payloader type wrapper.
- **Key symbols/config:** GObject type macros (`GST_TYPE_RTP_PCMU_PAY` etc.), instance/class structs inheriting `GstRTPBaseAudioPayload`.
- **Dependencies/integration:** Depends on `gst/rtp/gstrtpbaseaudiopayload.h`; implementation file (not shown) provides behavior and registration.
- **Risks/study notes:** Header is purely type plumbing; all packetization logic is elsewhere.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpqcelpdepay.c`
- **Purpose:** RTP depayloader for QCELP (RFC 2658), including bundled/interleaved frame handling.
- **Key symbols/config:** `FRAME_DURATION` (20 ms), `frame_size[]`, `get_frame_len()`, `count_packets()`, `flush_packets()`, `create_erasure_buffer()`, `gst_rtp_qcelp_depay_process()`.
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`; uses RTP helpers (`gstrtpbuffer`, `gstrtputils`) and pushes decoded `audio/qcelp` frames downstream.
- **Risks:** Interleave/bundling state is sensitive to malformed packets (`LLL/NNN`, invalid frame types); error handling mostly drops/erasure-fills, so timestamp continuity and concealment quality depend on upstream packet quality.
- **Study notes:** Good example of RTP depayloaders that reconstruct output ordering with temporary packet arrays.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpqcelpdepay.h`
- **Purpose:** Declares state for QCELP depayloader.
- **Key symbols/config:** `interleaved`, `bundling`, `GPtrArray *packets`.
- **Dependencies/integration:** Inherits `GstRTPBaseDepayload`; consumed by `.c` logic for interleave group assembly.
- **Risks/study notes:** Lifetime of `packets` is managed in finalize/flush paths; state must stay consistent across discontinuities.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpreddec.c`
- **Purpose:** RED decoder (RFC 2198) that unwraps main + redundant RTP blocks, mainly for WebRTC/FEC compatibility.
- **Key symbols/config:** Properties `pt`, `payloads`, `received`; per-SSRC timestamp/seq history (`RTP_HISTORY_MAX_SIZE`), validation in `rtp_red_buffer_is_valid()`, block extraction via `gst_rtp_red_create_from_*`.
- **Dependencies/integration:** Works with `rtpredcommon.h` helpers; outputs plain RTP packets to downstream elements like `rtpulpfecdec`.
- **Risks:** Recovery heuristics infer missing seq from timestamp deltas; unusual timestamp patterns can reduce recovery accuracy or cause warnings. History depth is fixed (16), so long offsets may fail recovery.
- **Study notes:** Important bridge element for Chrome-style RED-wrapped FEC streams.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpreddec.h`
- **Purpose:** RED decoder object layout.
- **Key symbols/config:** Pads, `pt`, `num_received`, `rtp_histories`, optional `payloads` set, `GMutex lock`.
- **Dependencies/integration:** Plain `GstElement` (not base depay class), chain-based packet transformer.
- **Risks/study notes:** `pt`/`payloads` are lock-protected; history tables are per SSRC and freed on dispose.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpredenc.c`
- **Purpose:** RED encoder (RFC 2198) that wraps RTP packets and optionally adds one redundant block from history.
- **Key symbols/config:** Properties `pt`, `distance`, `allow-no-red-blocks`, `sent`; `_alloc_red_packet_and_fill_headers()`, history queue helpers, TWCC extension pass-through workaround.
- **Dependencies/integration:** Uses `rtpredcommon.h`; intended before network send / before `rtpulpfecenc` compatibility paths.
- **Risks:** Ignores generic RTP extensions except targeted TWCC handling; large timestamp offsets or payload size can disable redundant block creation silently (falls back to non-redundant behavior).
- **Study notes:** `distance` tunes redundancy window; caps rewriting (`payload` field) is central to negotiation correctness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpredenc.h`
- **Purpose:** RED encoder object state declaration.
- **Key symbols/config:** `distance`, `allow_no_red_blocks`, `rtp_history`, caps-state flags, `twcc_ext_id`.
- **Dependencies/integration:** `GstElement` with manual sink/src pad chain/event functions.
- **Risks/study notes:** No explicit locking; assumes normal single-stream chain-thread usage.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsbcdepay.c`
- **Purpose:** SBC RTP depayloader with support for fragmented SBC frames and optional timestamp reconstruction.
- **Key symbols/config:** Property `ignore-timestamps`; `gst_rtp_sbc_depay_get_params()` computes frame length/sample count; adapter-based fragment reassembly; `GstAudioStreamAlign` for synthetic timestamps.
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`, outputs `audio/x-sbc`.
- **Risks:** Reads SBC payload header byte without explicit `payload_len >= 1` guard after RTP payload extraction; malformed packets can trigger drop/flush paths frequently.
- **Study notes:** Good reference for depayloaders that handle both framed and fragmented codec payloads.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsbcdepay.h`
- **Purpose:** SBC depayloader type/state definition.
- **Key symbols/config:** `rate`, `GstAdapter *adapter`, `ignore_timestamps`, `GstAudioStreamAlign *stream_align`.
- **Dependencies/integration:** Requires base depayload + adapter + audio helpers.
- **Risks/study notes:** Macro typo likely present: `GST_IS_RTP_SBC_DEPAY_CLASS(obj)` references `klass` token.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsbcpay.c`
- **Purpose:** SBC RTP payloader; aggregates SBC frames into MTU-sized RTP packets with 1-byte SBC payload header.
- **Key symbols/config:** Property `min-frames`; `gst_rtp_sbc_pay_get_frame_len()`, `gst_rtp_sbc_pay_drain_buffers()`, timestamp progression via `frame_duration`.
- **Dependencies/integration:** Extends `GstRTPBasePayload`; uses `GstAdapter` to batch frames.
- **Risks:** `min-frames` accepts `-1`, but stored as unsigned (`guint` in header), relying on wraparound behavior for “max MTU only” semantics.
- **Study notes:** Flushes on EOS/SEGMENT/FLUSH_STOP and DISCONT to avoid mixed frame groups.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsbcpay.h`
- **Purpose:** SBC payloader object declaration.
- **Key symbols/config:** Adapter, `last_timestamp`, `frame_length`, `frame_duration`, `min_frames`.
- **Dependencies/integration:** `GstRTPBasePayload` subclass backing `rtpsbcpay`.
- **Risks/study notes:** `min_frames` unsigned type is semantically awkward with signed property range in `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsirendepay.c`
- **Purpose:** Very simple Siren RTP depayloader.
- **Key symbols/config:** Fixed output caps `audio/x-siren, dct-length=320`; forced `clock_rate=16000`; payload passthrough via `gst_rtp_buffer_get_payload_buffer()`.
- **Dependencies/integration:** `GstRTPBaseDepayload`; drops non-audio RTP metadata.
- **Risks/study notes:** No deep payload validation beyond caps assumptions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsirendepay.h`
- **Purpose:** Siren depayloader type declaration.
- **Key symbols/config:** Thin struct wrapping `GstRTPBaseDepayload`.
- **Dependencies/integration:** Used by `rtpsirendepay` implementation.
- **Risks/study notes:** Formatting is unusual (`G_BEGIN_DECLS typedef ...`) but functionally standard.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsirenpay.c`
- **Purpose:** Siren RTP payloader for `audio/x-siren` with `dct-length=320`.
- **Key symbols/config:** `set_caps` validates payload type/name and fixed DCT length, sets frame-based payload options (`20/40` via base audio payload).
- **Dependencies/integration:** Inherits `GstRTPBaseAudioPayload`; outputs `application/x-rtp` with SIREN encoding.
- **Risks/study notes:** Strictly rejects non-320 DCT streams; minimal dynamic adaptation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsirenpay.h`
- **Purpose:** Siren payloader type declaration.
- **Key symbols/config:** Wrapper over `GstRTPBaseAudioPayload`.
- **Dependencies/integration:** Companion header for `rtpsirenpay`.
- **Risks/study notes:** No extra runtime state in struct.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpspeexdepay.c`
- **Purpose:** Speex RTP depayloader that also injects synthetic Speex header/comment packets to downstream decoder.
- **Key symbols/config:** `gst_rtp_speex_depay_setcaps()` builds 80-byte Speex ident header + static comment packet; mode selection via `gst_rtp_speex_depay_get_mode(rate)`.
- **Dependencies/integration:** `GstRTPBaseDepayload`; outputs `audio/x-speex`, fixed per-frame duration 20 ms.
- **Risks:** Assumes downstream accepts injected header/comment pre-roll; malformed/partial streams may fail silently after caps.
- **Study notes:** Behavior mirrors Ogg-Speex style initialization over RTP.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpspeexdepay.h`
- **Purpose:** Speex depayloader type declaration.
- **Key symbols/config:** Minimal `GstRTPBaseDepayload` subclass.
- **Dependencies/integration:** Used by depay implementation above.
- **Risks/study notes:** Header comments are truncated but no functional impact.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpspeexpay.c`
- **Purpose:** Speex RTP payloader expecting Speex streamheader-style input packets first.
- **Key symbols/config:** `packet` counter governs first two packets (`ident`, `comment`); `gst_rtp_speex_pay_parse_ident()` extracts rate/channels and sets output caps; later packets mapped 1:1 into RTP payload.
- **Dependencies/integration:** `GstRTPBasePayload`; uses `get_caps` to align sink `rate` with downstream `clock-rate`.
- **Risks:** If input stream does not begin with expected ident/comment packets, first-packet parse fails and element errors.
- **Study notes:** Hardcoded default PT 110 until proper negotiation/caps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpspeexpay.h`
- **Purpose:** Speex payloader type/state declaration.
- **Key symbols/config:** `guint64 packet` sequence index for streamheader parsing state.
- **Dependencies/integration:** Works with payloader `.c` packet-state machine.
- **Risks/study notes:** No additional safeguards in struct; behavior is entirely code-path driven.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstorage.c`
- **Purpose:** RTP packet window storage element used by FEC recovery flows.
- **Key symbols/config:** Properties `size-time` and read-only `internal-storage`; `gst_rtp_storage_chain()` appends to internal `RtpStorage`; custom query `"GstRtpStorage"` exposes storage object.
- **Dependencies/integration:** Plain `GstElement`, intended before jitterbuffer / before `rtpulpfecdec`.
- **Risks:** If `rtp_storage_append_buffer()` returns false, packet is not pushed downstream (silent drop semantics).
- **Study notes:** Core integration primitive for RTP loss recovery in gst-plugins-good FEC stack.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstorage.h`
- **Purpose:** RTP storage element type declaration.
- **Key symbols/config:** Holds `srcpad`, `sinkpad`, and internal `RtpStorage *storage`.
- **Dependencies/integration:** Includes local `rtpstorage.h` utility API.
- **Risks/study notes:** Macro names use `RTP_IS_STORAGE` (not `GST_IS_*`) but consistent inside file.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstreamdepay.c`
- **Purpose:** RFC 4571 stream depayloader (length-prefixed RTP/RTCP over connection-oriented transport).
- **Key symbols/config:** `GstBaseParse` subclass; 2-byte big-endian frame length parsing in `handle_frame`; caps name translation (`application/x-rtp-stream` ↔ `application/x-rtp` etc.).
- **Dependencies/integration:** Designed for TCP-style packetized streams; outputs raw RTP/RTCP/SRTP/SRTCP packets.
- **Risks:** Depends on correct upstream framing; corrupt length fields can stall/fragment parse progression.
- **Study notes:** Clean example of name-mapping caps negotiation between stream and packet domains.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstreamdepay.h`
- **Purpose:** Type declaration for stream depayloader.
- **Key symbols/config:** Empty instance struct over `GstBaseParse`.
- **Dependencies/integration:** Works with parser vfuncs in `.c`.
- **Risks/study notes:** No element-specific state; parser base handles buffering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstreampay.c`
- **Purpose:** RFC 4571 stream payloader (wraps RTP/RTCP packet with 2-byte length prefix).
- **Key symbols/config:** `sink_chain()` writes BE16 size then appends original packet; caps translation opposite of depay (`application/x-rtp` → `application/x-rtp-stream` etc.).
- **Dependencies/integration:** Simple `GstElement` with manual pads/events/queries.
- **Risks:** Rejects buffers > 65535 bytes; hard failure for oversized input.
- **Study notes:** Pair element to `rtpstreamdepay`; preserves metadata via `GST_BUFFER_COPY_ALL`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpstreampay.h`
- **Purpose:** Type declaration for stream payloader.
- **Key symbols/config:** Holds source/sink pads only.
- **Dependencies/integration:** Companion to `rtpstreampay` implementation.
- **Risks/study notes:** Macro style is older/verbose but standard GObject pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsv3vdepay.c`
- **Purpose:** Depayloads Sorenson SVQ3 RTP variant (`X-SV3V-ES` family), using heuristic packet-format interpretation.
- **Key symbols/config:** Config/data flags (`C/S/E`) guessed from payload header; adapter-based frame assembly keyed by marker bit and sequence continuity; dynamic caps with width/height + `codec_data` (`"SEQH"+len+data`).
- **Dependencies/integration:** `GstRTPBaseDepayload`; outputs `video/x-svq, svqversion=3`.
- **Risks:** Format is explicitly “no RFC / guessed”; high interoperability risk across senders, especially config parsing and fragmentation semantics.
- **Study notes:** Good legacy interoperability code, but fragile by design.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpsv3vdepay.h`
- **Purpose:** SVQ3 depayloader state declaration.
- **Key symbols/config:** Adapter, `configured`, `nextseq`, parsed `width`/`height`.
- **Dependencies/integration:** Supports discontinuity detection and reassembly in `.c`.
- **Risks/study notes:** State reset correctness is important after sequence gaps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtptheoradepay.c`
- **Purpose:** Theora RTP depayloader (draft-era payload format) handling config codebooks, fragmentation, and multi-packet payloads.
- **Key symbols/config:** Config parsing (`gst_rtp_theora_depay_parse_configuration`), in-band config conversion, codebook switching by 24-bit `ident`, fragment assembly (`F` field), packet type `TDT`, keyframe request via upstream `GstForceKeyUnit`.
- **Dependencies/integration:** Uses `GstAdapter`, `GstBufferList`, `GstRTPBaseDepayload` packet-lost callback; outputs `video/x-theora`.
- **Risks:** Complex parser with many edge paths; invalid lengths/headers can trigger frequent keyframe/config requests; recovery behavior depends on sender honoring force-keyunit events.
- **Study notes:** Strong example of depayloader-driven control feedback (packet-loss -> keyframe request).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtptheoradepay.h`
- **Purpose:** Theora depayloader state/types.
- **Key symbols/config:** `GstRtpTheoraConfig` (`ident`, `headers`), active config pointer, adapter/assembling state, `needs_keyframe`.
- **Dependencies/integration:** Backing state for dynamic codebook/config management.
- **Risks/study notes:** Config list lifecycle (`free_indents`) must align with state transitions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtptheorapay.c`
- **Purpose:** Theora RTP payloader implementing draft packetization with inline configuration support.
- **Key symbols/config:** Property `config-interval`; header collection and base64 `configuration` generation (`gst_rtp_theora_pay_finish_headers()`), ident hash via FNV1 (`fnv1hash.h`), fragmentation/aggregation in `gst_rtp_theora_pay_payload_buffer()`.
- **Dependencies/integration:** `GstRTPBasePayload`; consumes `video/x-theora` with streamheader buffers and emits RTP with Theora-specific payload header (`ident/F/TDT/#pkts`).
- **Risks:** Header-driven initialization is strict; missing/invalid streamheaders prevents robust negotiation. Fragmentation logic is complex and sensitive to MTU and length bookkeeping.
- **Study notes:** Complements depay side’s config switching; supports periodic config reinsertion on keyframes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtptheorapay.h`
- **Purpose:** Theora payloader runtime state declaration.
- **Key symbols/config:** Header queue, current packet assembly fields (`payload_pos`, `payload_left`, `payload_F/TDT/pkts`), cached config blob and resend interval metadata, parsed format (`pixel_format`, `width`, `height`).
- **Dependencies/integration:** Required for incremental packet assembly and periodic config insertion.
- **Risks/study notes:** Many mutable fields; correctness depends on proper reset/cleanup at state changes and flushes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpulpfecdec.c`
- **Purpose:** ULPFEC decoder (RFC 5109-style with WebRTC multiplexing behavior) recovering lost RTP packets using stored media+FEC packets.
- **Key symbols/config:** Properties `pt`, `storage`, `recovered`, `unrecovered`, `passthrough`; recovery pipeline in `gst_rtp_ulpfec_dec_handle_packet_loss()` and `gst_rtp_ulpfec_dec_recover*()`; bitmask math via `rtpulpfeccommon.h`.
- **Dependencies/integration:** Requires upstream `rtpstorage` (explicit property or custom query discovery); consumes `GstRTPPacketLost` events (typically from jitterbuffer); may rewrite sequence numbers unless passthrough.
- **Risks:** Recovery depends on accurate caps SSRC/PT and sufficient storage window; seqnum rewriting can surprise downstream components if passthrough mode changes mid-stream (handled with DISCONT flag).
- **Study notes:** Central recovery engine in GStreamer RTP FEC stack; includes detailed counters for diagnostics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpulpfecdec.h`
- **Purpose:** ULPFEC decoder state declaration.
- **Key symbols/config:** Properties/state fields for recovery stats, passthrough, caps tracking, media/FEC mapped packet collections (`info_media`, `info_fec`, `info_arr`), scratch buffer, seqnum management.
- **Dependencies/integration:** Includes local `rtpstorage.h` type and integrates with low-level FEC map info.
- **Risks/study notes:** Internal arrays/lists must remain in strict start/stop lifecycle; dispose asserts assume no leaked recovery-session state.

