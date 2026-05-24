# Research: sources/multimedia/ffmpeg/libavformat/rtpenc_rfc4175.c

Source group: `group-023572-061dbfdcd3c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_jpeg.c`
- **Purpose:** RTP packetizer for JPEG video per RFC 2435.
- **Important symbols/config:** `ff_rtp_send_jpeg`; parses JPEG markers (`DQT`, `SOF0`, `DHT`, `SOS`, `EOI`), computes RTP/JPEG `type` (0 for 4:2:2, 1 for 4:2:0), packet `off`, optional quant tables in first RTP packet.
- **Dependencies:** `rtpenc.h` (`RTPMuxContext`, `ff_rtp_send_data`), JPEG tables from `libavcodec/mjpeg.h` + `jpegtables.h`, bytestream writers.
- **Integration role:** Codec-specific payload builder called by RTP mux path for MJPEG streams.
- **Risks:** Very strict format support (baseline SOF0, 1x1 chroma blocks, specific sampling); partial/nonstandard Huffman tables are rejected; malformed marker layout can abort frame.
- **Study notes:** Good reference for “header pre-parse then fragment” pattern used by multiple RTP payloaders.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_latm.c`
- **Purpose:** RTP packetization for MPEG-4 Audio LATM (RFC 3016).
- **Important symbols/config:** `ff_rtp_send_latm`; builds `PayloadLengthInfo()` (0xFF run + remainder), fragments `PayloadMux()` by `max_payload_size`.
- **Dependencies:** `avformat.h`, `rtpenc.h`.
- **Integration role:** Audio-specific sender for AAC LATM payloads in RTP muxer.
- **Risks:** ADTS skip logic assumes 7-byte header when extradata missing; minimal validation for tiny/truncated input.
- **Study notes:** Simple two-phase framing: one LATM header, then payload fragmentation.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_mpegts.c`
- **Purpose:** Output format `rtp_mpegts`; wraps MPEG-TS muxing inside RTP muxing.
- **Important symbols/config:** `MuxChain` holds inner `mpegts_ctx`, `rtp_ctx`, reusable `AVPacket`, dict options (`mpegts_muxer_options`, `rtp_muxer_options`); `ff_rtp_mpegts_muxer`.
- **Dependencies:** `mux.h`, dynamic buffer I/O (`avio_open_dyn_buf`, `avio_close_dyn_buf`), `ff_mpegts_muxer`, `ff_rtp_muxer`.
- **Integration role:** “Chain muxer”: incoming elementary packets -> MPEG-TS packetization -> RTP transmission.
- **Risks:** Per-packet dyn-buffer allocate/free churn; timestamp rescaling correctness depends on per-stream timebase updates from MPEG-TS context.
- **Study notes:** Useful template for composing muxers through in-memory intermediate buffers.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_mpv.c`
- **Purpose:** RTP packetization for MPEG-1/2 video.
- **Important symbols/config:** `ff_rtp_send_mpegvideo`; builds 4-byte MPEG video RTP header (`temporal_reference`, begin/end slice, frame_type, begin_of_sequence).
- **Dependencies:** startcode scanner `avpriv_find_start_code`, `rtpenc.h`.
- **Integration role:** Legacy MPEG video payload formatter for RTP mux.
- **Risks:** Heuristic slice boundary splitting; comments note expectation that one full frame (with needed sequence header) is provided.
- **Study notes:** Demonstrates start-code-aware fragmentation rather than fixed-size splitting only.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_rfc4175.c`
- **Purpose:** RTP packetization for raw video (RFC 4175).
- **Important symbols/config:** `ff_rtp_send_raw_rfc4175`; supports limited pixel formats (`UYVY422`, `YUV422P10`, `YUV420P`, `RGB24`, `BGR24`), computes `xinc/yinc/pgroup`, emits per-line chunk headers with continuation flag.
- **Dependencies:** `rtpenc.h`, stream width/height/pix_fmt from codecpar.
- **Integration role:** Raw/uncompressed video RTP sender with scanline-based chunk mapping.
- **Risks:** Unsupported formats silently return; partial payload copy loop can truncate on bounds check (`copy_offset + length > size`).
- **Study notes:** Good example of RFC4175 line/offset bookkeeping and interlaced field signaling.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_vc2hq.c`
- **Purpose:** Experimental RTP payloading for VC-2 HQ (draft v1).
- **Important symbols/config:** `send_packet`, `send_picture`, `ff_rtp_send_vc2hq`; parse Dirac data units and Golomb-coded transform params; payload parse code `0xEC`.
- **Dependencies:** Dirac parse-code constants, bitreader/Golomb readers, `rtpenc.h`.
- **Integration role:** Codec-specific packetizer for VC-2 HQ over RTP.
- **Risks:** Draft/experimental format; limited parse-code coverage; malformed bitstreams can break parsing/fragment assumptions.
- **Study notes:** Two-level fragmentation model: metadata fragment first, then slice-bearing fragments.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_vp8.c`
- **Purpose:** RTP packetizer for VP8 (based on older draft payload spec).
- **Important symbols/config:** `ff_rtp_send_vp8`; builds VP8 payload descriptor with PictureID from `frame_count`; clears partition-start bit after first packet.
- **Dependencies:** `rtpenc.h`.
- **Integration role:** VP8 RTP sender used by RTP muxer.
- **Risks:** Uses draft-era descriptor assumptions; no advanced VP8 partition signaling beyond basic start/fragment behavior.
- **Study notes:** Minimal descriptor + fixed fragmentation strategy.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_vp9.c`
- **Purpose:** Experimental RTP packetizer for VP9 (draft v02).
- **Important symbols/config:** `ff_rtp_send_vp9`; one-byte required descriptor, marks first fragment then final fragment.
- **Dependencies:** `rtpenc.h`.
- **Integration role:** VP9 RTP sender in experimental mode.
- **Risks:** Draft format, limited descriptor features (no scalability/SS metadata); inline comment says “clear end bit” while code clears begin bit (`~0x08`), worth reviewing for maintenance clarity.
- **Study notes:** Very small implementation, easy to compare against finalized RFC behavior.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpenc_xiph.c`
- **Purpose:** RTP packetization for Xiph codecs (Vorbis/Theora) per RFC 5215 + Theora draft.
- **Important symbols/config:** `ff_rtp_send_xiph`; identifies payload class (`xdt`: config/comment/raw), supports raw-frame aggregation with `num_frames`, fragmentation states `frag` 0..3.
- **Dependencies:** `rtpenc.h`, RTP Xiph constants, timestamp/delay checks.
- **Integration role:** Handles both config/comment/control-like payloads and media frames for Xiph RTP streams.
- **Risks:** Uses fixed `RTP_XIPH_IDENT`; relies on buffered aggregation state (`num_frames`, `buf_ptr`) across calls.
- **Study notes:** Demonstrates mixed-mode sender: packet aggregation for small raw frames and fragmentation for large/config frames.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpproto.c`
- **Purpose:** URLProtocol implementation for `rtp://` transport over UDP (RTP + RTCP, optional FEC).
- **Important symbols/config:** `RTPContext`; AVOptions include `ttl`, `buffer_size`, `pkt_size`, `connect`, `write_to_source`, `sources`, `block`, `fec`, `localaddr`, `timeout`; core ops `rtp_open/read/write/close`.
- **Dependencies:** UDP protocol layer (`ffurl_*`, `ff_udp_*`), IP source filters (`ff_ip_parse_*`), poll/network helpers.
- **Integration role:** Low-level network I/O backend used by RTSP/SDP/RTP demuxers and muxers.
- **Risks:** Complex option-driven behavior; retry/port-pair setup logic is subtle; `write_to_source` can drop directionality until first inbound packet; timeout math and nonblocking paths are easy to regress.
- **Study notes:** Central file for understanding FFmpeg RTP socket lifecycle and peer/source filtering.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtpproto.h`
- **Purpose:** Public internal declarations for RTP protocol helpers.
- **Important symbols/config:** `ff_rtp_set_remote_url`, `ff_rtp_get_local_rtp_port`.
- **Dependencies:** `url.h`.
- **Integration role:** Bridge used by RTSP code to set peer ports after SETUP negotiation.
- **Risks:** Tiny API surface; correctness depends on `rtpproto.c` behavior.
- **Study notes:** Entry points to trace when debugging RTSP UDP peer wiring.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtsp.c`
- **Purpose:** Shared RTSP/SDP core for setup, parsing, transport negotiation, and packet fetch glue.
- **Important symbols/config:** AVOption tables (`ff_rtsp_options`, `sdp_options`, `rtp_options`); SDP parser (`ff_sdp_parse`, `sdp_parse_line`); command/reply parser (`ff_rtsp_read_reply*`, `ff_rtsp_send_cmd*`); transport setup (`ff_rtsp_make_setup_request`, `ff_rtsp_open_transport_ctx`); packet fetch (`ff_rtsp_fetch_packet`).
- **Dependencies:** RTP/RDT parsers, RTP protocol, HTTP auth/tunneling, TLS, MPEG-TS parser, network/poll APIs.
- **Integration role:** Core engine used by both `rtspdec.c` and `rtspenc.c`, plus SDP and raw RTP demux paths.
- **Risks:** Very large state machine with many server quirks (Real, WMS, SAT>IP), multiple transports, async reply storage; high regression surface in parsing and timeout handling.
- **Study notes:** Read in phases: options/state structs -> SDP parse -> RTSP command flow -> setup negotiation -> packet receive loop.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtsp.h`
- **Purpose:** RTSP internal types, constants, flags, and function contracts.
- **Important symbols/config:** `RTSPState`, `RTSPStream`, `RTSPMessageHeader`, transport enums, flags like `RTSP_FLAG_FILTER_SRC`, `RTSP_FLAG_PREFER_TCP`, option-related fields (`pkt_size`, `stimeout`, port range, TLS opts).
- **Dependencies:** RTP demux types, network/http auth/internal headers.
- **Integration role:** Shared ABI for RTSP/SDP/RTP modules across muxer/demuxer code.
- **Risks:** Struct is large and tightly coupled; field semantics must stay aligned with `rtsp.c`, `rtspdec.c`, `rtspenc.c`.
- **Study notes:** Best starting point before tracing RTSP runtime behavior.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtspcodes.h`
- **Purpose:** RTSP status codes/method enums and mapping helper.
- **Important symbols/config:** `enum RTSPStatusCode`, `rtsp_status_strings`, `RTSP_STATUS_CODE2STRING`, `enum RTSPMethod`, `ff_rtsp_averror`.
- **Dependencies:** `libavformat/http.h` for HTTP/RTSP error mapping.
- **Integration role:** Common constants used by RTSP parsing, command handling, and error conversion.
- **Risks:** Static table coverage/consistency matters for diagnostics; typo in one status string (“no Allowed”) is cosmetic.
- **Study notes:** Useful for interpreting status-code-driven control flow in dec/mux code.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtspdec.c`
- **Purpose:** RTSP demuxer implementation (client + listen/server mode behaviors).
- **Important symbols/config:** `rtsp_read_header/read_packet/read_seek/read_close`; listen-side handlers (`rtsp_read_announce/setup/record/options`); streaming command parser; keepalive logic; async command APIs for `SET_PARAMETER`.
- **Dependencies:** `rtsp.c` shared APIs, RTP/RDT parsers, network/TLS/url helpers.
- **Integration role:** User-facing RTSP input demuxer that drives connection lifecycle and packet retrieval.
- **Risks:** Stateful transitions (`IDLE/PAUSED/STREAMING/SEEKING`) and Real-specific subscription logic are fragile; UDP timeout fallback to TCP can mask underlying network issues.
- **Study notes:** Separate client path (`ff_rtsp_connect`) from listen path (`rtsp_listen`) when debugging.

## FILE: `sources/multimedia/ffmpeg/libavformat/rtspenc.c`
- **Purpose:** RTSP muxer implementation for publishing streams.
- **Important symbols/config:** `ff_rtsp_setup_output_streams` (ANNOUNCE + stream control URLs), `rtsp_write_header` (connect + RECORD), `rtsp_write_packet`, `ff_rtsp_tcp_write_packet` (RTP-over-RTSP interleaving), `rtsp_write_close`.
- **Dependencies:** RTSP core, chained RTP mux contexts, dyn packet buffers, poll/network.
- **Integration role:** User-facing RTSP output demuxer counterpart that sends RTP streams via negotiated RTSP transport.
- **Risks:** TCP interleaving path relies on parsing dyn buffer packet framing correctly; control-channel reads during writes can fail stream with `EPIPE`.
- **Study notes:** Key path for understanding FFmpeg “RTSP publish” behavior.

## FILE: `sources/multimedia/ffmpeg/libavformat/s337m.c`
- **Purpose:** Demuxer for SMPTE 337M wrapped payloads (focus: Dolby E).
- **Important symbols/config:** Marker detection macros for 16/20/24-bit LE preambles; `s337m_get_offset_and_codec`; `s337m_probe`; byte-swap helpers.
- **Dependencies:** `spdif.h` byte-swapping, AVIO packet reads, codec/stream creation.
- **Integration role:** Detects framed ancillary audio payloads and exposes Dolby E packets as subtitle? (audio) stream packets.
- **Risks:** Narrow support: only specific data-type and frame sizes accepted; unknown variants return `AVERROR_PATCHWELCOME`.
- **Study notes:** Probe logic counts consistent marker cadence to reduce false positives.

## FILE: `sources/multimedia/ffmpeg/libavformat/samidec.c`
- **Purpose:** SAMI subtitle demuxer.
- **Important symbols/config:** `SAMIContext` with `FFDemuxSubtitlesQueue`; `sami_probe`; `sami_read_header` parses SMIL-like chunks, captures pre-`<SYNC>` header as extradata, sets packet `pts` from `Start`.
- **Dependencies:** subtitle queue helpers (`subtitles.h`), text reader/SMIL extract helpers, `AVBPrint`.
- **Integration role:** Converts SAMI text timeline into packetized subtitle stream for decoders.
- **Risks:** Parser is format-tolerant but simple; malformed timing/overflow guarded but unsupported corner markup may degrade parsing.
- **Study notes:** Good example of subtitle demux pattern: parse-all-at-header-time, queue packets, then generic subtitle packet reader.

