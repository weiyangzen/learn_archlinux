# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppassthroughpay.h

Source group: `group-025011-c7f624a17424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp2tpay.c`
- **Purpose:** RTP payloader for MPEG-2 TS (`video/mpegts`) per RFC 2250 (`rtpmp2tpay`).
- **Key symbols/config:** `gst_rtp_mp2t_pay_handle_buffer()`, `gst_rtp_mp2t_pay_flush()`, sink requires 188-byte TS packets, src caps `encoding-name=MP2T`, `clock-rate=90000`, static PT `MP2T` or dynamic.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `gstrtpbuffer` sizing helpers, `gst_rtp_copy_meta`.
- **Integration role:** Buffers TS bytes in adapter, emits RTP payloads aligned to 188-byte multiples, carries input PTS/duration to packetized output.
- **Risks/study notes:** No deep TS validation; payload truncation logic depends on MTU and may leave small remainder until next buffer/EOS flush.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp2tpay.h`
- **Purpose:** Type/state declaration for MP2T payloader.
- **Key symbols/config:** `GstRTPMP2TPay` fields: `adapter`, `first_ts`, `duration`.
- **Dependencies:** `gstrtpbasepayload.h`, `gstadapter.h`.
- **Integration role:** Stores packet accumulation/timestamp bookkeeping for `.c` implementation.
- **Risks/study notes:** Minimal state; behavior mostly driven by base-class callbacks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4adepay.c`
- **Purpose:** RTP depayloader for MP4A-LATM AAC (`rtpmp4adepay`) per RFC 3016.
- **Key symbols/config:** `setcaps` parses LATM `config` into `codec_data`, `numSubFrames`, sample rate/channels/frame length; `process` handles framed vs non-framed detection via marker bit and emits subframes.
- **Dependencies:** `GstRTPBaseDepayload`, `GstAdapter`, `GstBitReader`, RTP marker semantics.
- **Integration role:** Converts RTP payload aggregation into `audio/mpeg, mpegversion=4, stream-format=raw`, with per-subframe PTS/duration.
- **Risks/study notes:** Complex bit parsing/shifted config path is fragile; malformed `config` falls back with warnings and may produce incomplete caps fidelity.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4adepay.h`
- **Purpose:** Type/state declaration for MP4A depayloader.
- **Key symbols/config:** `adapter`, `numSubFrames`, `frame_len`, `framed`.
- **Dependencies:** `gstrtpbasedepayload.h`, `gstadapter.h`.
- **Integration role:** Holds parser/aggregation state across RTP packets.
- **Risks/study notes:** `framed` auto-detection state is sticky until reset/change-state.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4apay.c`
- **Purpose:** RTP payloader for AAC raw to MP4A-LATM (`rtpmp4apay`) per RFC 3016.
- **Key symbols/config:** Parses input `codec_data` (`gst_rtp_mp4a_pay_parse_audio_config`), builds StreamMuxConfig, sets outcaps with `cpresent=0` and serialized `config`, fragments AU with LATM length header bytes.
- **Dependencies:** `GstRTPBasePayload`, `gst/audio`, RTP buffer API.
- **Integration role:** Converts one-AU input buffers to one/more RTP packets; sets marker on final fragment.
- **Risks/study notes:** Assumes complete AUs as input; wrong/missing codec_data breaks negotiation or packet correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4apay.h`
- **Purpose:** Type/state declaration for MP4A payloader.
- **Key symbols/config:** `rate`, `params`, `profile`, `streamtype`, `config`.
- **Dependencies:** `gstrtpbasepayload.h`.
- **Integration role:** Stores SDP-related and codec config used for output caps/packetization.
- **Risks/study notes:** String/in-buffer config ownership must stay in sync with renegotiation paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4gdepay.c`
- **Purpose:** Generic MPEG4 RTP depayloader (`MPEG4-GENERIC`, RFC 3640) for audio/video/application.
- **Key symbols/config:** Custom bit parser (`GstBsParse`), AU-header parsing (`sizelength`, `indexlength`, etc.), AU reordering queue by AU-index, optional ADTS stripping for broken senders.
- **Dependencies:** `GstRTPBaseDepayload`, `GstAdapter`, `GQueue`, RTP timestamps/marker.
- **Integration role:** Reassembles/defragments and de-interleaves AUs, pushes ordered `audio/mpeg` or `video/mpeg` buffers/lists with calculated timing.
- **Risks/study notes:** High complexity around AU index heuristics and broken streams; correctness sensitive to malformed headers and interleave edge cases.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4gdepay.h`
- **Purpose:** State definition for MP4 generic depayloader.
- **Key symbols/config:** Full RFC3640 header-field sizes, AU index tracking (`max_AU_index`, `next_AU_index`), `packets` queue, ADTS-detection flags.
- **Dependencies:** `gstrtpbasedepayload.h`, `gstadapter.h`.
- **Integration role:** Central persistent state for reordering/fragment assembly logic.
- **Risks/study notes:** Many counters are `guint` with sentinel `-1`; relies on unsigned wrap conventions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4gpay.c`
- **Purpose:** Generic MPEG4 ES payloader (`MPEG4-GENERIC`, RFC 3640) for audio/video.
- **Key symbols/config:** Parses audio/video config to derive `streamtype/profile/mode/rate`, emits outcaps incl. `sizelength=13,indexlength=3,indexdeltalength=3`, fragments AUs with 4-byte AU-header block.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `GstBitReader`.
- **Integration role:** Takes one AU buffer, packetizes into RFC3640 RTP fragments with correct AU-size semantics and marker handling.
- **Risks/study notes:** Fixed AU header field widths may not suit all profiles/modes; expects valid `codec_data` before operation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4gpay.h`
- **Purpose:** Type/state declaration for MP4 generic payloader.
- **Key symbols/config:** `adapter`, timing/discont fields, caps metadata fields (`params`, `profile`, `streamtype`, `mode`, `config`), `frame_len`.
- **Dependencies:** `gstrtpbasepayload.h`, `gstadapter.h`.
- **Integration role:** Holds packetization and advertised SDP config state.
- **Risks/study notes:** Cleanup/reset must clear both adapter and negotiated config to avoid stale caps.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4vdepay.c`
- **Purpose:** RTP depayloader for MPEG-4 Visual ES (`MP4V-ES`, RFC 3016).
- **Key symbols/config:** `setcaps` builds `video/mpeg` with optional `codec_data` from `config`; `process` accumulates payloads in adapter and flushes on RTP marker.
- **Dependencies:** `GstRTPBaseDepayload`, `GstAdapter`, `gst/video`.
- **Integration role:** Reassembles possibly fragmented VOP payloads into complete downstream buffers.
- **Risks/study notes:** Marker-bit reliance; missing/wrong markers can delay or over-aggregate output.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4vdepay.h`
- **Purpose:** State declaration for MP4V depayloader.
- **Key symbols/config:** Single `adapter` field.
- **Dependencies:** `gstrtpbasedepayload.h`, `gstadapter.h`.
- **Integration role:** Minimal state for packet reassembly.
- **Risks/study notes:** No extra guards for long accumulation if stream is malformed.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4vpay.c`
- **Purpose:** RTP payloader for MPEG-4 video ES (`MP4V-ES`, RFC 3016), preferred over generic MP4 pay for autoplugging.
- **Key symbols/config:** Parses start codes (`VOS/VOP/GOP`), tracks/updates in-band config, optional periodic config insertion via `config-interval` property, MTU fragmentation with marker on last packet.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, MPEG start-code parsing helpers.
- **Integration role:** Converts startcode-delimited video ES into RTP packets and manages signaling/config refresh policy.
- **Risks/study notes:** Stream parsing assumes startcode alignment; config insertion policy (`-1`, interval) can alter bitrate/latency.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp4vpay.h`
- **Purpose:** State declaration for MP4V payloader.
- **Key symbols/config:** `adapter`, timing, `profile`, `config`, `need_config`, `config_interval`, `last_config`.
- **Dependencies:** `gstrtpbasepayload.h`, `gstadapter.h`.
- **Integration role:** Supports config detection/insertion and batching before flush.
- **Risks/study notes:** `send_config` naming vs `need_config` can be confusing; behavior driven in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpadepay.c`
- **Purpose:** RTP depayloader for MPEG audio (`MPA`, RFC 2038).
- **Key symbols/config:** Strips 4-byte MPA RTP header; outputs payload as `audio/mpeg,mpegversion=1`; sets `RESYNC` on marker.
- **Dependencies:** `GstRTPBaseDepayload`, `gstrtpbuffer`, audio meta utilities.
- **Integration role:** Simple unwrapping from RTP to MPEG audio elementary data.
- **Risks/study notes:** No reassembly by fragment offset (commented FIXME); split MPEG frames can propagate partial data downstream.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpadepay.h`
- **Purpose:** Type declaration for MPA depayloader.
- **Key symbols/config:** No custom state beyond base depayloader.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Structural type glue for plugin registration/casts.
- **Risks/study notes:** Statelessness means correctness depends fully on per-packet validity.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpapay.c`
- **Purpose:** RTP payloader for MPEG audio (`MPA`, RFC 2038).
- **Key symbols/config:** Adapter accumulation, 4-byte fragmentation header with `Frag_offset`, flush on MTU/EOS, PT defaults to static MPA.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, RTP buffer APIs.
- **Integration role:** Fragments MPEG audio payload across RTP packets while preserving common PTS/duration.
- **Risks/study notes:** Tracks only latest duration (`duration = duration`), so multi-buffer duration accumulation semantics are limited.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpapay.h`
- **Purpose:** State declaration for MPA payloader.
- **Key symbols/config:** `adapter`, `first_ts`, `duration`.
- **Dependencies:** `gstrtpbasepayload.h`, `gstadapter.h`.
- **Integration role:** Stores packet group timing for current fragmented output unit.
- **Risks/study notes:** Small state surface; flush/reset ordering is important.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmparobustdepay.c`
- **Purpose:** Depayloader for `MPA-ROBUST` / draft X-MP3 formats (RFC 5219), including ADU deinterleave + ADU→MP3 reconstruction.
- **Key symbols/config:** `GstADUFrame`, MP3 header parser (`mp3_type_frame_length_from_header`), deinterleave table (`deinter[256]`), reservoir/backpointer-aware reconstruction, dummy-frame insertion for overlap repair.
- **Dependencies:** `GstRTPBaseDepayload`, `GstAdapter`, `GQueue`, `GstByteWriter`.
- **Integration role:** Handles robust RTP MP3 transport semantics beyond simple payload stripping, then pushes valid MP3 frames downstream.
- **Risks/study notes:** Most complex logic in this group; sensitive to malformed headers, continuation framing, and memory lifecycle under error paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmparobustdepay.h`
- **Purpose:** State declaration for robust MPA depayloader.
- **Key symbols/config:** Fragment adapter, descriptor flag, interleave trackers (`last_ii/last_icc`), deinterleave slots, ADU queue, reconstruction cursor and `GstByteWriter`.
- **Dependencies:** `gstrtpbasedepayload.h`, `gstadapter.h`, `gstbytewriter.h`.
- **Integration role:** Encodes full deinterleave/rebuild state machine.
- **Risks/study notes:** Large mutable state implies reset correctness is critical on state changes/flushes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpvdepay.c`
- **Purpose:** RTP depayloader for MPEG video ES (`MPV`, RFC 2250).
- **Key symbols/config:** Removes 4-byte MPEG video header (+optional 4-byte extension when `T` set), outputs payload as MPEG video.
- **Dependencies:** `GstRTPBaseDepayload`, `gstrtpbuffer`, `gst/video`.
- **Integration role:** Lightweight RTP unwrapping for MPEG video packets.
- **Risks/study notes:** Always advertises `mpegversion=2` (explicit FIXME); may misdescribe MPEG-1 content.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpvdepay.h`
- **Purpose:** Type declaration for MPV depayloader.
- **Key symbols/config:** No custom fields.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Boilerplate type glue.
- **Risks/study notes:** Stateless operation, limited protocol robustness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpvpay.c`
- **Purpose:** RTP payloader for MPEG-2 ES video (`MPV`, RFC 2250).
- **Key symbols/config:** Adapter + flush loop emits 4-byte MPEG video header (zeroed), marker on final fragment, PT default static MPV, clock 90000.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `gstrtpbuffer`.
- **Integration role:** Fragments raw MPEG ES bytes into RTP packets with required payload header.
- **Risks/study notes:** MPEG-specific header fields are not populated beyond zero; limited advanced signaling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmpvpay.h`
- **Purpose:** State declaration for MPV payloader.
- **Key symbols/config:** `adapter`, `first_ts`, `duration`.
- **Dependencies:** `gstrtpbasepayload.h`, `gstadapter.h`.
- **Integration role:** Holds accumulation timing for flush decisions.
- **Risks/study notes:** Similar pattern to MPA/MP2T payloaders.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpopusdepay.c`
- **Purpose:** Opus RTP depayloader (RFC 7587 + `MULTIOPUS` interoperability).
- **Key symbols/config:** `setcaps` supports standard OPUS and multiopus string fields (`encoding-params`, `num_streams`, `coupled_streams`, `channel_mapping`), honors `sprop-maxcapturerate`, marker→`RESYNC`.
- **Dependencies:** `GstRTPBaseDepayload`, RTP/audio helpers, caps parsing utilities.
- **Integration role:** Produces `audio/x-opus` with channel mapping family 0/1 and parsed multichannel metadata.
- **Risks/study notes:** Strict string-based field parsing for multiopus; invalid SDP-like values reject caps.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpopusdepay.h`
- **Purpose:** Type declaration for Opus depayloader.
- **Key symbols/config:** No custom runtime fields.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Minimal type shell for callbacks in `.c`.
- **Risks/study notes:** Header formatting (`G_BEGIN_DECLS typedef ...`) is unusual but functionally straightforward.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpopuspay.c`
- **Purpose:** Opus RTP payloader with RFC 7587 support plus multiopus (WebRTC-style) and DTX filtering.
- **Key symbols/config:** `dtx` property drops tiny empty packets, `setcaps` builds OPUS vs MULTIOPUS outcaps fields, `getcaps` adapts sink caps based on downstream encoding-name support, initial marker handling.
- **Dependencies:** `GstRTPBasePayload`, audio caps negotiation, RTP meta copy.
- **Integration role:** Wraps Opus frames into RTP while advertising SDP-compatible parameters for mono/stereo or multichannel interop.
- **Risks/study notes:** Multiopus interoperability is non-standardized; negotiation depends on downstream caps correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpopuspay.h`
- **Purpose:** State declaration for Opus payloader.
- **Key symbols/config:** `dtx`, `marker`.
- **Dependencies:** `gstrtpbasepayload.h`.
- **Integration role:** Stores runtime behavior toggles for packet emission/marker policy.
- **Risks/study notes:** Simple state, but marker transitions matter for decoder resync behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppassthroughpay.c`
- **Purpose:** RTP passthrough element masquerading as payloader for RTSP server integration (`rtppassthroughpay`).
- **Key symbols/config:** Properties `pt`, `stats`, `seqnum/timestamp(+offset)`, `retimestamp-mode`; chain function rewrites payload type optionally and can regenerate RTP timestamp from PTS.
- **Dependencies:** Plain `GstElement` + RTP buffer API + segment timing.
- **Integration role:** Bridges already-payloaded RTP into pipelines expecting a payloader, while exposing payloader-like controls/telemetry.
- **Risks/study notes:** `mtu`, `timestamp-offset`, `seqnum-offset` setters are intentionally no-op/fixme; retimestamping requires valid segment/clock-rate and can alter stream continuity expectations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppassthroughpay.h`
- **Purpose:** Type/state/API declaration for RTP passthrough payloader.
- **Key symbols/config:** `GstRtpPassthroughPayRetimestampMode` enum, fields for pads/caps/segment and RTP tracking (`pt`, `ssrc`, `seqnum`, `timestamp`).
- **Dependencies:** Core `gst/gst.h`.
- **Integration role:** Defines plugin API-visible retimestamp enum (since 1.26) and runtime state layout.
- **Risks/study notes:** State mirrors live RTP headers; incorrect external property assumptions (offset setters) can mislead users.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmadepay.c`
- **Purpose:** RTP depayloader for G.711 A-law (`PCMA`).
- **Key symbols/config:** `setcaps` maps `clock-rate` to `audio/x-alaw` rate; `process` extracts payload, sets duration from payload bytes, marker→`RESYNC`.
- **Dependencies:** `GstRTPBaseDepayload`, RTP/audio helpers.
- **Integration role:** Straight packet-to-audio frame unwrap for telephony streams.
- **Risks/study notes:** Assumes 1 byte/sample mono; robust and simple.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmadepay.h`
- **Purpose:** Type declaration for PCMA depayloader.
- **Key symbols/config:** No custom fields.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Boilerplate for registration/casting.
- **Risks/study notes:** Header comment appears truncated but not functionally relevant.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmapay.c`
- **Purpose:** RTP payloader for G.711 A-law (`PCMA`).
- **Key symbols/config:** Subclasses `GstRTPBaseAudioPayload`, configures sample-based mode and 1 octet/sample, static PT default PCMA.
- **Dependencies:** `gstrtpbaseaudiopayload`, RTP payload base class.
- **Integration role:** Delegates packetization largely to base audio payloader with PCMA-specific caps/options.
- **Risks/study notes:** Narrow sink caps (`rate=8000`) may require upstream conversion for non-8k streams.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmapay.h`
- **Purpose:** Type declaration for PCMA payloader.
- **Key symbols/config:** Inherits `GstRTPBaseAudioPayload`.
- **Dependencies:** `gstrtpbaseaudiopayload.h`.
- **Integration role:** Class shell for base-audio payloader behavior.
- **Risks/study notes:** Minimal custom state reduces maintenance risk.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmudepay.c`
- **Purpose:** RTP depayloader for G.711 μ-law (`PCMU`).
- **Key symbols/config:** Same pattern as PCMA depay: payload extraction, duration from bytes/clock-rate, marker→`RESYNC`.
- **Dependencies:** `GstRTPBaseDepayload`, RTP/audio helpers.
- **Integration role:** Converts RTP PCMU packets into `audio/x-mulaw`.
- **Risks/study notes:** Assumes mono sample-based mapping; simple and predictable.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmudepay.h`
- **Purpose:** Type declaration for PCMU depayloader.
- **Key symbols/config:** No custom runtime state.
- **Dependencies:** `gstrtpbasedepayload.h`.
- **Integration role:** Boilerplate type for plugin integration.
- **Risks/study notes:** Header comment truncation similar to PCMA counterpart.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmupay.c`
- **Purpose:** RTP payloader for G.711 μ-law (`PCMU`).
- **Key symbols/config:** Uses `GstRTPBaseAudioPayload`, sample-based mode, 1 byte/sample, PT/clock defaults to static PCMU/8000.
- **Dependencies:** `gstrtpbaseaudiopayload`, RTP core.
- **Integration role:** Standard telephony payloader; base class handles pacing/packet splitting.
- **Risks/study notes:** Like PCMA pay, constrained sink caps imply conversion responsibility upstream.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtppcmupay.h`
- **Purpose:** Type declaration for PCMU payloader.
- **Key symbols/config:** Inherits `GstRTPBaseAudioPayload`.
- **Dependencies:** `gstrtpbaseaudiopayload.h`.
- **Integration role:** Class definition only.
- **Risks/study notes:** Very low complexity; behavior mostly inherited.

