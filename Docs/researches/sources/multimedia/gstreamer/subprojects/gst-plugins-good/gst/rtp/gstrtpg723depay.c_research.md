# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg723depay.c

Source group: `group-025008-951e0d7cf832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg722pay.c`
- **Purpose:** RTP payloader for `audio/G722` (RFC 3551 behavior), outputting `application/x-rtp` with `encoding-name=G722`.
- **Key symbols/config:** `gst_rtp_g722_pay_setcaps()`, `gst_rtp_g722_pay_getcaps()`, fixed RTP clock-rate `8000` despite input sample rate `16000`, static PT default `GST_RTP_PAYLOAD_G722`.
- **Dependencies:** `GstRTPBaseAudioPayload`, `gstrtpchannels.h` (channel-order path is currently disabled), `gst/audio/audio.h`.
- **Integration role:** Negotiates RTP caps and samplebits so base audio payload packetization works for G.722’s RTP clocking quirk.
- **Risks/study notes:** Sink template is mono-only (`channels=1`) but code still stores `channels`; disabled channel-order code suggests historical incomplete multichannel path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg722pay.h`
- **Purpose:** Type/class declaration for `GstRtpG722Pay`.
- **Key symbols/config:** `GstRtpG722Pay` extends `GstRTPBaseAudioPayload` and stores `rate`, `channels`.
- **Dependencies:** GLib type macros, `gstrtpbaseaudiopayload.h`.
- **Integration role:** Exposes instance state used by `setcaps()` logic in `.c`.
- **Risks/study notes:** Minimal state; behavior mostly in base class + `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg723depay.c`
- **Purpose:** Depayloads RTP G.723 to `audio/G723`.
- **Key symbols/config:** `setcaps()` enforces `channels=1`, `clock-rate=8000`; `process()` validates payload length (`>=4`), propagates marker as `RESYNC`.
- **Dependencies:** `GstRTPBaseDepayload`, `gst/rtp/gstrtpbuffer.h`.
- **Integration role:** Simple payload extraction with fixed-caps src pad.
- **Risks/study notes:** Very strict format assumptions; short/invalid payloads are dropped with warning, no deeper frame parsing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg723depay.h`
- **Purpose:** Type declaration for G.723 depayloader.
- **Key symbols/config:** `GstRtpG723Depay` extends `GstRTPBaseDepayload` with no extra fields.
- **Dependencies:** RTP depayload base header.
- **Integration role:** Thin wrapper; all logic in `.c`.
- **Risks/study notes:** No per-stream state means low complexity, limited recovery behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg723pay.c`
- **Purpose:** Payloads `audio/G723` into RTP G723.
- **Key symbols/config:** `G723_FRAME_DURATION=30ms`; `size_tab` for valid frame classes (24/20/4 bytes); adapter-based accumulation + `min_ptime`/packet fill checks.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `gstrtputils.h`.
- **Integration role:** Performs framing validation, buffering, RTP timestamp/duration assignment, marker/discont handling.
- **Risks/study notes:** Drops invalid frame sizes silently as `GST_FLOW_OK` after warning; assumes upstream buffer boundaries align with codec frame units.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg723pay.h`
- **Purpose:** Type/state declaration for G.723 payloader.
- **Key symbols/config:** `adapter`, `duration`, `timestamp`, `discont`.
- **Dependencies:** Base payload + adapter facilities.
- **Integration role:** Stores packetization queue and timing state used in flush/push logic.
- **Risks/study notes:** Stateful queue requires clean state transitions; `.c` resets on state changes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg726depay.c`
- **Purpose:** Depayload RTP G.726 / AAL2-G726 variants to `audio/x-adpcm, layout=g726`.
- **Key symbols/config:** Property `force-aal2` (default `TRUE`), bitrate/block_align derived from `encoding-name`, optional bit reshuffling for non-AAL2.
- **Dependencies:** `GstRTPBaseDepayload`, `gstrtputils.h` (meta dropping).
- **Integration role:** Negotiates exact ADPCM caps and converts packing format if required.
- **Risks/study notes:** Default forced AAL2 may hide sender errors but can mismatch strict peers; reshuffle code is bitrate-sensitive and easy to regress.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg726depay.h`
- **Purpose:** Type declaration for G.726 depayloader state.
- **Key symbols/config:** Fields: `aal2`, `force_aal2`, `bitrate`, `block_align`.
- **Dependencies:** RTP depayload base.
- **Integration role:** Holds negotiated packing mode and output format values.
- **Risks/study notes:** Correctness depends on `setcaps()` populating all fields before first packet.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg726pay.c`
- **Purpose:** Payloads G.726 ADPCM into RTP, supports G726-* and AAL2-G726-* names.
- **Key symbols/config:** `force-aal2` property default `TRUE`; `setcaps()` negotiates encoding-name via peer caps intersection; non-AAL2 path bit-reshuffles payload bytes in-place.
- **Dependencies:** `GstRTPBaseAudioPayload`, peer caps query APIs.
- **Integration role:** Adapts sender output format to receiver capability while setting samplebits per bitrate.
- **Risks/study notes:** Complex negotiation string construction/intersection; defaults can force AAL2 even when non-AAL2 is preferable.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg726pay.h`
- **Purpose:** Type declaration for G.726 payloader state.
- **Key symbols/config:** `aal2`, `force_aal2`, `bitrate`.
- **Dependencies:** Audio payload base.
- **Integration role:** Backing state for negotiation/packing decisions.
- **Risks/study notes:** Minor style anomaly (`G_BEGIN_DECLS` on typedef line) is mostly readability/maintenance risk.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg729depay.c`
- **Purpose:** Depayloads RTP G.729 to `audio/G729`.
- **Key symbols/config:** Enforces mono/8k in `setcaps()`, payload minimum 2 bytes (supports Annex B CN size), marks `RESYNC` on RTP marker.
- **Dependencies:** RTP base depay + `gstrtputils` meta filtering.
- **Integration role:** Pass-through payload extraction with basic validity checks.
- **Risks/study notes:** No deep parsing beyond coarse length rule (`payload_len % 10 == 2` logs CNG); malformed mixed payloads may pass through.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg729depay.h`
- **Purpose:** Type declaration for G.729 depayloader.
- **Key symbols/config:** No custom instance fields.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Base-class driven depayloader shell.
- **Risks/study notes:** Behavior is intentionally minimal.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg729pay.c`
- **Purpose:** RTP payloader for `audio/G729`, including Annex B CN handling assumptions.
- **Key symbols/config:** Assumes buffers are `N*10` plus optional trailing `2` bytes CN; adapter-based aggregation; computes min/max payload length from MTU and `ptime`/`min_ptime`/`max_ptime`.
- **Dependencies:** `GstAdapter`, RTP base payload timing/packet sizing APIs.
- **Integration role:** Main pacing and packet sizing component for G.729 RTP streams.
- **Risks/study notes:** Hard input-format assumptions are strict; invalid sizes raise `GST_FLOW_ERROR`. RTP-time resync logic on discont/CN is subtle and timing-sensitive.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg729pay.h`
- **Purpose:** State definition for G.729 payloader.
- **Key symbols/config:** `adapter`, `next_ts`, `next_rtp_time`, `first_ts`, `first_rtp_time`, `discont`.
- **Dependencies:** RTP base payload + adapter.
- **Integration role:** Tracks absolute PTS and RTP clock continuity across packet batches.
- **Risks/study notes:** Timestamp drift bugs would likely stem from this state.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgsmdepay.c`
- **Purpose:** Depayload RTP GSM to `audio/x-gsm`.
- **Key symbols/config:** `setcaps()` sets mono + negotiated clock rate (default 8k), `process()` forwards payload and maps marker to `RESYNC`.
- **Dependencies:** RTP depayload base, `gstrtputils` meta cleanup.
- **Integration role:** Lightweight GSM RTP extractor.
- **Risks/study notes:** No payload-length validation beyond RTP helper returning payload buffer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgsmdepay.h`
- **Purpose:** Type declaration for GSM depayloader.
- **Key symbols/config:** Struct wraps base depayload only.
- **Dependencies:** Base depayload headers.
- **Integration role:** Minimal type registration.
- **Risks/study notes:** Low complexity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgsmpay.c`
- **Purpose:** Payloads `audio/x-gsm` into RTP GSM.
- **Key symbols/config:** Validates sink caps type strictly (`audio/x-gsm`); current implementation sends one input buffer per RTP packet; MTU overflow is hard error.
- **Dependencies:** RTP base payload + audio meta copy helper.
- **Integration role:** Basic GSM packetizer with static/dynamic PT negotiation.
- **Risks/study notes:** No fragmentation logic; large upstream buffers fail.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgsmpay.h`
- **Purpose:** Type declaration for GSM payloader.
- **Key symbols/config:** No extra state over `GstRTPBasePayload`.
- **Dependencies:** RTP base payload.
- **Integration role:** Thin wrapper.
- **Risks/study notes:** Functional limits are in `.c`, not state design.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgstdepay.c`
- **Purpose:** Depayloads custom `encoding-name=X-GST` RTP back into arbitrary GStreamer buffers/caps/events.
- **Key symbols/config:** 8-byte custom subheader parse (`C/CV/D/ETYPE/Frag_offset`), adapter-based reassembly, inline caps/event parsing via variable-length prefix, cached `current_caps/current_CV`.
- **Dependencies:** `GstAdapter`, RTP depayload base, `gst/video/video.h` for force-key-unit request event.
- **Integration role:** Bidirectional control plane + data plane bridge for GStreamer-native RTP transport.
- **Risks/study notes:** Fragment-offset and inline parsing are fragile; missing caps triggers upstream key-unit request. Error paths drop packets but try to recover via adapter reset.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgstdepay.h`
- **Purpose:** Type/state declaration for X-GST depayloader.
- **Key symbols/config:** `adapter`, `current_CV`, `current_caps`, cached `tags`, `stream_id`.
- **Dependencies:** Adapter + RTP depayload + caps/tag types.
- **Integration role:** Stores stream metadata/caps continuity across fragmented packets.
- **Risks/study notes:** State consistency (CV/caps/tags reset paths) is central.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgstpay.c`
- **Purpose:** Payloads arbitrary GStreamer buffers/events/caps into custom `X-GST` RTP format.
- **Key symbols/config:** `config-interval` property, CV rotation (`current_CV/next_CV`), inline caps/event serialization with varlen prefix, adapter + pending `GstBufferList` fragmentation with custom 8-byte header.
- **Dependencies:** RTP base payload, adapter, video force-key-unit event helpers.
- **Integration role:** Companion to `rtpgstdepay`; transports both media payload and selected downstream events/tags.
- **Risks/study notes:** Event/caps packet timing is nontrivial (delayed flush to get meaningful timestamp). Parsing contract must stay lockstep with depay implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpgstpay.h`
- **Purpose:** State/type definition for X-GST payloader.
- **Key symbols/config:** `pending_buffers`, `adapter`, header `flags/etype`, CV tracking, metadata cache (`stream_id`, `taglist`), `config_interval`, `force_config`.
- **Dependencies:** RTP base payload + adapter + tag/caps infrastructure.
- **Integration role:** Holds control/data packetization state between buffers/events.
- **Risks/study notes:** Multiple mutable fields increase reset/flush correctness burden.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph261depay.c`
- **Purpose:** Depayload RTP H.261 (RFC 4587) into frame buffers.
- **Key symbols/config:** Uses `GstRtpH261PayHeader` (`sbit/ebit/i` etc.), adapter frame assembly until marker, `leftover` byte merge for bit-level continuity, start-code detection gate.
- **Dependencies:** `GstAdapter`, RTP buffer helpers, shared header struct from `gstrtph261pay.h`.
- **Integration role:** Reconstructs complete H.261 bitstream frames from fragmented RTP payloads.
- **Risks/study notes:** Bit-boundary handling is delicate; start-code heuristics skip data until a picture start is seen.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph261depay.h`
- **Purpose:** Type/state declaration for H.261 depayloader.
- **Key symbols/config:** `adapter`, `start` state, `leftover` partial byte.
- **Dependencies:** Adapter + RTP depayload base.
- **Integration role:** Minimal state for fragmentation and alignment repair.
- **Risks/study notes:** `leftover` correctness is critical to avoid bitstream corruption.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph261pay.c`
- **Purpose:** Payloads `video/x-h261` to RTP H.261 with RFC 4587-compliant fragmentation at MB/GOB boundaries.
- **Key symbols/config:** Large VLC parse tables (`mba/mtype/mvd/cbp/tcoeff`), bit-reader parser pipeline, `offset`-based stream bit-continuity shift, fragment header synthesis (`GstRtpH261PayHeader`).
- **Dependencies:** RTP base payload, `gstbitreader`, shared header definitions, video meta helpers.
- **Integration role:** Intelligent packetizer that preserves decodability/interoperability under MTU constraints.
- **Risks/study notes:** High algorithmic complexity; parser failures can silently reduce robustness. Endianness-sensitive header bitfields and extensive bit math deserve targeted tests/fuzzing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph261pay.h`
- **Purpose:** Type declarations and RTP H.261 payload header bitfield struct.
- **Key symbols/config:** `GstRtpH261PayHeader` with endian-specific layout; `GST_RTP_H261_PAYLOAD_HEADER_LEN=4`; payloader state includes `offset`, `timestamp`.
- **Dependencies:** RTP base payload, adapter, GLib endianness macros.
- **Integration role:** ABI contract between H.261 pay/depay for payload header packing.
- **Risks/study notes:** Bitfield ABI portability is compiler/endian-sensitive by nature.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263depay.c`
- **Purpose:** Depayload RTP H.263 per RFC 2190 (modes A/B/C) into `video/x-h263`.
- **Key symbols/config:** Mode detection via `F/P`, bit stitching via `SBIT/EBIT` + `leftover`, adapter accumulation until marker, optional SDP `a-framesize` parsing into output caps.
- **Dependencies:** RTP depayload base, adapter, video meta utils.
- **Integration role:** Handles legacy H.263 RTP packet formats and reconstructs frame bitstream.
- **Risks/study notes:** Relies on heuristics for frame start and I/P inference with buggy payloaders; complex bit merging can mis-handle malformed streams.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263depay.h`
- **Purpose:** State/type declaration for H.263 depayloader.
- **Key symbols/config:** `offset`, `leftover`, `psc_I`, `adapter`, `start`.
- **Dependencies:** Adapter + RTP depayload.
- **Integration role:** Carries cross-packet reconstruction and frame-type hints.
- **Risks/study notes:** `psc_I` trust model is codec-interoperability workaround, not strict spec purity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263pay.c`
- **Purpose:** Payloads H.263 video to RTP RFC 2190 with mode A/B logic (mode C scaffolded but effectively unsupported).
- **Key symbols/config:** Huge VLC decode tables for MB parsing; property `modea-only`; full-frame vs GOB/MB fragmentation based on MTU; Mode B package header filling with quant/MVD context.
- **Dependencies:** RTP base payload, video helpers, math utilities, custom structs from `gstrtph263pay.h` (implied).
- **Integration role:** Advanced packetizer choosing fragmentation granularity for interoperability and MTU compliance.
- **Risks/study notes:** Very high complexity and legacy bitstream assumptions; comments indicate known limitations (ignored GSTUF bits, no mode C). This is a prime candidate for regression tests around edge MTUs and malformed frames.

