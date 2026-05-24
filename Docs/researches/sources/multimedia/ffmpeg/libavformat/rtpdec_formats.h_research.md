# Research: sources/multimedia/ffmpeg/libavformat/rtpdec_formats.h

Source group: `group-023570-920553852055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/rtmphttp.c`
- **Purpose:** Implements RTMPT/RTMPTS tunneling by wrapping RTMP data in repeated HTTP(S) POST requests.
- **Important symbols/config:** `RTMP_HTTPContext`, `rtmp_http_open/read/write/close`, `rtmp_http_send_cmd`, option `ffrtmphttp_tls`, defaults `RTMPT_DEFAULT_PORT=80`.
- **Dependencies:** FFmpeg URL/HTTP layer (`ffurl_*`, `ff_http_do_new_request`), AVOptions, `av_url_split`, `av_usleep`.
- **Integration role:** Registered as `ff_ffrtmphttp_protocol`; used by `rtmpproto.c` when URL scheme is `rtmpt`/`rtmpts`.
- **Risks:** Poll/idle loop can generate extra traffic; nonblocking mode returns `EAGAIN` frequently; manual buffer growth with `int` sizes could be stress-sensitive.
- **Study notes:** Follow session bootstrap (`/open/1` -> `client_id`) and command cycle (`send`/`idle`/`close`) to understand RTMP-over-HTTP behavior.

## `sources/multimedia/ffmpeg/libavformat/rtmppkt.c`
- **Purpose:** Core RTMP packet and AMF encode/decode utilities (read/write chunked RTMP packets, parse/write AMF primitives).
- **Important symbols/config:** `ff_rtmp_packet_read[_internal]`, `ff_rtmp_packet_write`, `ff_rtmp_packet_create/destroy`, `ff_rtmp_check_alloc_array`, AMF helpers (`ff_amf_*`), header modes `RTMP_PS_*`.
- **Dependencies:** `bytestream`, `url.h` network I/O, `flv.h` constants, libavutil memory/intfloat/logging.
- **Integration role:** Used heavily by `rtmpproto.c` for all control/media command exchange.
- **Risks:** Complex partial-chunk state transfer across `prev_pkt` can be fragile; large channel IDs trigger dynamic array growth; write path notes syscall inefficiency (`FIXME`).
- **Study notes:** Understand per-channel history (`prev_pkt`) first; it is key to compressed headers and fragmented chunk reassembly.

## `sources/multimedia/ffmpeg/libavformat/rtmppkt.h`
- **Purpose:** Public RTMP packet/AMF interface and protocol constants for libavformat RTMP code.
- **Important symbols/config:** `RTMPPacket`, `RTMPPacketType`, `RTMPChannel`, `RTMP_PS_*`, function declarations for packet and AMF helpers.
- **Dependencies:** `bytestream`, `avformat`, `url`.
- **Integration role:** Shared contract between `rtmpproto.c`, `rtmppkt.c`, and any RTMP-related components.
- **Risks:** API relies on caller-managed memory and correct state tracking (`prev_pkt` arrays), so misuse can corrupt stream handling.
- **Study notes:** Treat this as the RTMP wire-structure map before diving into implementation files.

## `sources/multimedia/ffmpeg/libavformat/rtmpproto.c`
- **Purpose:** Full RTMP protocol engine: URL parsing, transport setup (tcp/tls/http-tunnel/encrypted), handshake, auth, command state machine, FLV<->RTMP conversion.
- **Important symbols/config:** `RTMPContext`, `ClientState`, `rtmp_open/read/write/seek/pause/close`, handshake/auth helpers, AMF command generators (`gen_*`), option table `rtmp_options`.
- **Dependencies:** `rtmppkt.*`, `rtmpcrypt.h`, `network/url`, optional `zlib` for SWF verification, AVOptions/logging/memory.
- **Integration role:** Registers `rtmp/rtmpe/rtmps/rtmpt/rtmpte/rtmpts` URL protocols; central RTMP transport for demux/mux paths.
- **Risks:** Very large stateful code path; reconnect/auth flows are easy to regress; many dynamic allocations/string manipulations; mixed client/server logic increases complexity.
- **Study notes:** Read in phases: `rtmp_open` flow, handshake, invoke/result handlers, then FLV packetization (`append_flv_data`, `rtmp_write`).

## `sources/multimedia/ffmpeg/libavformat/rtp.c`
- **Purpose:** Static RTP payload-type mapping helpers (PT <-> codec metadata/encoding names).
- **Important symbols/config:** `rtp_payload_types[]`, `ff_rtp_get_codec_info`, `ff_rtp_get_payload_type`, `ff_rtp_enc_name`, `ff_rtp_codec_id`.
- **Dependencies:** AVCodec/AVFormat parameter structures, AVOptions lookup for muxer override.
- **Integration role:** Shared by RTP mux/demux/SDP logic to resolve static PTs and dynamic fallback (`RTP_PT_PRIVATE + idx`).
- **Risks:** Table is intentionally limited/legacy; static mappings can be ambiguous (multiple codecs for same PT entries).
- **Study notes:** Pay attention to codec-specific exceptions (notably G.722 nominal clock handling and H263 RFC mode handling).

## `sources/multimedia/ffmpeg/libavformat/rtp.h`
- **Purpose:** RTP/RTCP common constants and function declarations.
- **Important symbols/config:** `RTP_PT_PRIVATE`, `RTP_VERSION`, `RTCPType` enum, `RTP_PT_IS_RTCP`, `NTP_TO_RTP_FORMAT`.
- **Dependencies:** codec/media type headers and AVFormat types.
- **Integration role:** Base header consumed by RTP muxers, depacketizers, and RTCP routines.
- **Risks:** Mostly definitions; behavioral risk comes from downstream use of these constants/macros.
- **Study notes:** Keep as quick reference for PT ranges and RTCP packet ID meanings.

## `sources/multimedia/ffmpeg/libavformat/rtp_av1.h`
- **Purpose:** Shared AV1 RTP bitfield definitions and LEB128 helper routines.
- **Important symbols/config:** OBU and aggregation-header bit masks (`AV1F_*`), `calc_leb_size`, `write_leb`, `write_leb_n`, `parse_leb`.
- **Dependencies:** `libavutil/log.h` for parse error reporting.
- **Integration role:** Used by AV1 RTP packetizer/depacketizer implementations to encode/decode OBU lengths safely.
- **Risks:** LEB parsing is correctness-critical; malformed inputs are guarded but still high-impact if checks are altered.
- **Study notes:** Understand `parse_leb` overflow rules; they enforce AV1 spec bounds for 32-bit size output.

## `sources/multimedia/ffmpeg/libavformat/rtpdec.c`
- **Purpose:** Generic RTP demux core: packet validation/reordering, RTCP parsing/reporting, jitter/loss stats, dynamic payload dispatch.
- **Important symbols/config:** `rtp_dynamic_protocol_handler_list`, `ff_rtp_parse_open/packet/close`, reordering queue helpers, `ff_rtp_send_rtcp_feedback`, `ff_rtp_check_and_send_back_rr`.
- **Dependencies:** RTP dynamic handlers (`rtpdec_formats.h`), SRTP (`srtp.h`), URL/AVIO/network/time helpers.
- **Integration role:** Central entry point for RTP reception in RTSP and related demux flows.
- **Risks:** Sequence/reorder logic is subtle; queue overflow and packet-loss behavior directly affect playback continuity and feedback quality.
- **Study notes:** Follow packet lifecycle: header checks -> sequence validation -> queueing/depacketization -> `finalize_packet` timestamp normalization.

## `sources/multimedia/ffmpeg/libavformat/rtpdec.h`
- **Purpose:** RTP demux public/internal API and state structures.
- **Important symbols/config:** `RTPDemuxContext`, `RTPStatistics`, `RTPDynamicProtocolHandler`, `RTPPacket`, parse/send helper declarations.
- **Dependencies:** AVPacket/AVFormat, RTP constants, URL and SRTP types.
- **Integration role:** Contract between RTP core (`rtpdec.c`) and codec-specific dynamic handlers.
- **Risks:** Extensibility surface is wide; handler callbacks must obey strict packet/timestamp semantics.
- **Study notes:** Read this before implementing new depacketizers; callback signatures and context fields define required behavior.

## `sources/multimedia/ffmpeg/libavformat/rtpdec_ac3.c`
- **Purpose:** RTP depacketizer for AC-3 per RFC 4184, including fragment reassembly.
- **Important symbols/config:** `PayloadContext` (`nr_frames`, `last_frame`, `timestamp`, `fragment`), `ac3_handle_packet`, marker-bit completion logic.
- **Dependencies:** dynamic AVIO buffer helpers (`avio_open_dyn_buf`, `ff_rtp_finalize_packet`).
- **Integration role:** Registered as `ff_ac3_dynamic_handler` in RTP handler list.
- **Risks:** Fragment sequence consistency depends on RTP delivery; mismatches drop assembly and can cause audible gaps.
- **Study notes:** Frame type handling (`0/1/2/3`) is the core; marker bit indicates final fragment emission.

## `sources/multimedia/ffmpeg/libavformat/rtpdec_amr.c`
- **Purpose:** RTP AMR/AMR-WB depacketization (RFC 3267) for octet-aligned mono streams.
- **Important symbols/config:** frame size tables (`frame_sizes_nb/wb`), `PayloadContext` fmtp flags, `amr_parse_sdp_line`, `amr_handle_packet`.
- **Dependencies:** SDP fmtp parsing via `ff_parse_fmtp`, channel layout utilities.
- **Integration role:** Provides `ff_amr_nb_dynamic_handler` and `ff_amr_wb_dynamic_handler`.
- **Risks:** Rejects unsupported configs (non-octet-align, CRC/interleaving/channels!=1); malformed TOC/data lengths produce partial packets or errors.
- **Study notes:** TOC scanning determines frame count; output repacks each frame with FT bits from TOC.

## `sources/multimedia/ffmpeg/libavformat/rtpdec_asf.c`
- **Purpose:** Microsoft RTP/ASF handling, including SDP header extraction and ASF packet reconstruction.
- **Important symbols/config:** `ff_wms_parse_sdp_a_line`, `rtp_asf_fix_header`, `asfrtp_parse_packet`, `PayloadContext` packetizer buffers.
- **Dependencies:** ASF demux internals, RTSP state, base64 decode, dynamic AVIO buffer pipeline.
- **Integration role:** Hooks Windows Media SDP specifics and dynamic handlers `ff_ms_rtp_asf_pfv/pfa`.
- **Risks:** Complex packet-splitting semantics (`mflags`, `len_off`) can desync reconstruction; relies on ASF header quirks workaround.
- **Study notes:** Distinguish two modes: fragmented ASF packet assembly vs multiple ASF packets per RTP packet (`0x40` flag behavior).

## `sources/multimedia/ffmpeg/libavformat/rtpdec_av1.c`
- **Purpose:** AV1 RTP depacketizer (AV1 RTP v1.0), rebuilding OBUs/TDs and handling fragmentation/loss robustly.
- **Important symbols/config:** `PayloadContext` fragment/keyframe state, `av1_handle_packet`, fmtp parse (`profile/level-idx/tier`), `av1_need_keyframe`.
- **Dependencies:** `rtp_av1.h` LEB helpers, AV1 OBU type constants, RTP core callback model.
- **Integration role:** Registered as `ff_av1_dynamic_handler`; feeds assembled AV1 access units to decoder pipeline.
- **Risks:** Fragment loss handling intentionally drops temporal units; incorrect seq/timestamp continuity triggers discard until keyframe.
- **Study notes:** Key mechanisms are OBU size-field restoration and fragment bookkeeping (`frag_obu_size`, `frag_pkt_leb_pos`, `needs_td`).

## `sources/multimedia/ffmpeg/libavformat/rtpdec_dv.c`
- **Purpose:** RTP depacketizer for DV (RFC 6469) using timestamp-grouped fragment buffering.
- **Important symbols/config:** `PayloadContext` (`buf`, `timestamp`, `bundled_audio`), `dv_handle_packet`, SDP fmtp parser (`audio=bundled`).
- **Dependencies:** dynamic AVIO buffering and generic RTP finalize helper.
- **Integration role:** Registered as `ff_dv_dynamic_handler`.
- **Risks:** Timestamp discontinuity flushes pending frame; lost final marker delays/loses output frame.
- **Study notes:** Simple model: append until marker bit, then emit full DV frame packet.

## `sources/multimedia/ffmpeg/libavformat/rtpdec_formats.h`
- **Purpose:** Declarations/registry surface for RTP depacketizer handlers and shared helpers.
- **Important symbols/config:** extern `RTPDynamicProtocolHandler` declarations (AC3/AMR/AV1/H26x/etc), helper declarations for H264 and WMS SDP parsing.
- **Dependencies:** `rtpdec.h`.
- **Integration role:** Central header that lets `rtpdec.c` compile the handler list and lets handlers share utility prototypes.
- **Risks:** Registry drift risk if declarations and compiled objects diverge.
- **Study notes:** Use this file as the index of supported dynamic RTP payload formats in libavformat.

