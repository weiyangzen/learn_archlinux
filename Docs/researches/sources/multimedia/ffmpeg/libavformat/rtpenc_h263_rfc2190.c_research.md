# Research: sources/multimedia/ffmpeg/libavformat/rtpenc_h263_rfc2190.c

Source group: `group-023571-30af2390123e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_g726.c`
- **Purpose:** Registers RTP dynamic handlers for G.726 ADPCM bitrates (16/24/32/40 kbps), including little-endian and AAL2 naming variants.
- **Important symbols/config:** `RTP_G726_HANDLER` macro generates `g726_<bitrate>_init` and two `RTPDynamicProtocolHandler` entries; init sets `bits_per_coded_sample` and derived `bit_rate`.
- **Dependencies:** `AVFormatContext`/`AVStream` codec parameters and RTP handler registry (`rtpdec_formats.h`).
- **Integration role:** SDP `enc_name` matching (`AAL2-G726-*`, `G726-*`) maps incoming RTP to `AV_CODEC_ID_ADPCM_G726` or `AV_CODEC_ID_ADPCM_G726LE`.
- **Risks:** `bit_rate` is computed from `sample_rate`; bad SDP/sample-rate metadata propagates incorrect bitrate signaling.
- **Study notes:** Minimal depacketizer: no payload parsing, only metadata setup.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_h261.c`
- **Purpose:** Depacketizes RTP/H.261 (RFC 4587), including bit-level reassembly across packet boundaries.
- **Important symbols/config:** `PayloadContext` (`buf`, `endbyte`, `endbyte_bits`, `timestamp`), `h261_handle_packet`, `RTP_H261_PAYLOAD_HEADER_SIZE`, handler `ff_h261_dynamic_handler` (`static_payload_id=31`).
- **Dependencies:** `get_bits` helpers for misaligned SBIT/EBIT recovery, dynamic AVIO buffers, `ff_rtp_finalize_packet`.
- **Integration role:** Buffers fragments per RTP timestamp, flushes on marker bit, advertises `AVSTREAM_PARSE_FULL`.
- **Risks:** Packet loss or mismatched SBIT/EBIT can produce partial corruption; timestamp discontinuity drops buffered frame.
- **Study notes:** Good reference for “byte merge” logic when payload headers define bit offsets.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_h263.c`
- **Purpose:** Depacketizes H.263+ RTP payload per RFC 4629 (H263-1998/H263-2000).
- **Important symbols/config:** `ff_h263_handle_packet` parses 16-bit payload header (`P`, `V`, `PLEN`, `PEBIT`), optional VRC/picture headers; prepends 2-byte startcode prefix if `P` set.
- **Dependencies:** `AV_RB16`, packet allocation/copy, RTP dynamic handlers for two `enc_name`s.
- **Integration role:** Shared parser for both `ff_h263_1998_dynamic_handler` and `ff_h263_2000_dynamic_handler`.
- **Risks:** Optional fields are skipped but not interpreted; malformed header lengths fail hard.
- **Study notes:** Contrasts with RFC 2190 path (`rtpdec_h263_rfc2190.c`) where fragmentation and bit stitching are stateful.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_h263_rfc2190.c`
- **Purpose:** Depacketizes legacy H.263 RTP format (RFC 2190), with fallback detection for RFC 2429/4629 streams.
- **Important symbols/config:** Stateful `PayloadContext` (`buf`, `endbyte_bits`, `timestamp`, `newformat`), mode A/B/C header parsing, `newformat` switch to `ff_h263_handle_packet`.
- **Dependencies:** `get_bits` for bit-level stitch, dynamic buffers, cross-call into RFC 4629 parser.
- **Integration role:** Static payload type 34 handler; assembles fragmented H.263 frames and marks key packets via `i` bit.
- **Risks:** Format auto-detection heuristic may misclassify edge streams; packet loss around bit offsets causes artifacts.
- **Study notes:** Contains robust recovery paths for mismatched start/end skip bits.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_h264.c`
- **Purpose:** RTP depacketizer for H.264 (RFC 3984), SDP fmtp parsing, single NAL/STAP-A/FU-A handling.
- **Important symbols/config:** `PayloadContext` stores `packetization_mode`, profile/level, debug counters; `parse_h264_sdp_line`, `sdp_parse_fmtp_config_h264`, `h264_handle_packet`; helpers `ff_h264_handle_aggregated_packet`, `ff_h264_handle_frag_packet`.
- **Dependencies:** base64 decode for `sprop-parameter-sets`, `ff_parse_fmtp`, shared RTP helpers, codec extradata allocation.
- **Integration role:** Builds Annex B framed packets (`00 00 00 01`), feeds parser with `AVSTREAM_PARSE_FULL`.
- **Risks:** Interleaved mode (2) unsupported; STAP-B/MTAP/FU-B unimplemented; malformed aggregation lengths fail.
- **Study notes:** Core reusable helpers are consumed by HEVC depacketizer too.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_hevc.c`
- **Purpose:** RTP depacketizer for HEVC/H.265 payloads (single NAL, AP, FU) with SDP fmtp extraction for VPS/SPS/PPS/SEI.
- **Important symbols/config:** `PayloadContext` includes `using_donl_field`, `profile_id`, parameter-set buffers; `hevc_sdp_parse_fmtp_config`, `hevc_handle_packet`.
- **Dependencies:** Reuses H.264 helpers (`ff_h264_parse_sprop_parameter_sets`, aggregated/fragment packet helpers), `ff_parse_fmtp`.
- **Integration role:** Produces Annex B NAL units; maps SDP out-of-band parameter sets into `codecpar->extradata`.
- **Risks:** No multilayer support (`lid != 0`), PACI unsupported, strict checks on `tid` and NAL type.
- **Study notes:** DONL/DOND handling is conditional and tied to SDP flags (`sprop-max-don-diff`, `sprop-depack-buf-*`).

### `sources/multimedia/ffmpeg/libavformat/rtpdec_ilbc.c`
- **Purpose:** SDP-only setup for iLBC RTP mode negotiation (20ms/30ms frame mode).
- **Important symbols/config:** `ilbc_parse_fmtp` sets `block_align` to 38 or 50 via `mode`; `ff_ilbc_dynamic_handler`.
- **Dependencies:** `ff_parse_fmtp`, SDP line parsing helpers.
- **Integration role:** Validates required fmtp mode so generic packet path can treat payload as complete frames.
- **Risks:** Missing/unsupported mode is fatal (`EINVAL`).
- **Study notes:** No custom `parse_packet`; relies on generic RTP payload extraction.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_jpeg.c`
- **Purpose:** Depacketizes RTP/JPEG (RFC 2435) and synthesizes full interchange JPEG headers for output packets.
- **Important symbols/config:** `PayloadContext` tracks frame buffer, timestamp, cached quant tables; `jpeg_create_header`, `create_default_qtables`, `jpeg_parse_packet`.
- **Dependencies:** MJPEG Huffman tables (`jpegtables.h`), bytestream writers, dynamic AVIO buffering.
- **Integration role:** Reassembles scan payload fragments by offset, inserts SOI/DQT/DHT/SOF0/SOS and final EOI.
- **Risks:** Packet loss detected by offset mismatch; unsupported `type > 1`; q-table inconsistencies can degrade decode.
- **Study notes:** Good template for converting RTP payload format into fully decodable containerless image bitstream.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_latm.c`
- **Purpose:** Depacketizes MP4A-LATM (RFC 3016), including RTP fragment reassembly and extraction of multiple LATM access units.
- **Important symbols/config:** `PayloadContext` (`dyn_buf`, `buf`, `pos`, `len`, `timestamp`), `latm_parse_packet`, `parse_fmtp_config`.
- **Dependencies:** dynamic buffer APIs, bitreader for LATM config, hex config parsing (`ff_hex_to_data`).
- **Integration role:** Parses SDP `config` into AAC extradata; returns multiple AU packets from one RTP payload via repeated `buf=NULL` calls.
- **Risks:** Only supports constrained config (`audio_mux_version=0`, `same_time_framing=1`, single program/layer); others return `PATCHWELCOME`.
- **Study notes:** Demonstrates split-phase parse (`buf` first, then queued packet extraction).

### `sources/multimedia/ffmpeg/libavformat/rtpdec_mpa_robust.c`
- **Purpose:** Depacketizes loss-tolerant MP3 ADU RTP format (RFC 5219), handling complete ADUs and fragmented continuations.
- **Important symbols/config:** `PayloadContext` (`adu_size`, fragment dynbuf, split queue), `mpa_robust_parse_rtp_header`, `mpa_robust_parse_packet`.
- **Dependencies:** AVIO dynamic buffers, endian helpers, packet splitting state.
- **Integration role:** Outputs `AV_CODEC_ID_MP3ADU` frames and supports queued extra ADUs via `buf=NULL` follow-up calls.
- **Risks:** Strict continuation/size/timestamp checks; malformed headers or inconsistent fragments drop data.
- **Study notes:** Mixes two buffering modes: fragmentation (`fragment`) and leftover complete-frame queue (`split_buf`).

### `sources/multimedia/ffmpeg/libavformat/rtpdec_mpeg12.c`
- **Purpose:** Shared depacketizer for MPEG-1/2 audio/video RTP static payloads.
- **Important symbols/config:** `mpeg_parse_packet` strips 4-byte MPEG RTP header; strips extra 4-byte MPEG-2 video extension when flagged.
- **Dependencies:** `AV_RB32`, generic packet allocation.
- **Integration role:** Bound to static PT 14 (MP3) and PT 32 (MPEG2VIDEO) handlers.
- **Risks:** Minimal validation; assumes payload content is decoder-ready after header stripping.
- **Study notes:** Very small glue module; useful baseline for “header-strip then pass-through” RTP formats.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_mpeg4.c`
- **Purpose:** RTP depacketization for MP4V-ES and MPEG4-GENERIC AAC (RFC 3640 AU headers).
- **Important symbols/config:** `PayloadContext` AU header format fields (`sizelength`, `indexlength`, etc.), `rtp_parse_mp4_au`, `aac_parse_packet`, extensible `attr_names` map.
- **Dependencies:** bitreader, SDP fmtp parser, extradata hex decode, internal frame staging buffer.
- **Integration role:** Parses AU-header sections, supports multiple AUs per RTP packet and fragmented AAC AU reassembly.
- **Risks:** Optional AU fields (CTS/DTS/RAP) not fully parsed; invalid AU size/state errors can reset staging.
- **Study notes:** `attr_names` table centralizes fmtp validation/range checks; good pattern for strict config parsing.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_mpegts.c`
- **Purpose:** RTP depacketizer for MPEG-TS payload (PT 33), delegating payload parsing to MPEG-TS parser.
- **Important symbols/config:** `PayloadContext` keeps `MpegTSContext` and leftover bytes; `mpegts_init/close`, `mpegts_handle_packet`.
- **Dependencies:** `avpriv_mpegts_parse_open/packet/close`.
- **Integration role:** Ignores RTP timestamps (`RTP_NOTS_VALUE`) and emits TS-demuxed packets from RTP payload stream.
- **Risks:** Partial parse leftovers require careful `buf=NULL` draining; errors mapped to `EAGAIN`, potentially hiding root causes.
- **Study notes:** Shows RTP-to-demuxer chaining pattern.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_opus.c`
- **Purpose:** Depacketizes Opus RTP (RFC 7587), generates minimal OpusHead extradata, computes packet duration from TOC.
- **Important symbols/config:** `opus_duration`, `opus_write_extradata`, `opus_parse_fmtp` (`sprop-maxcapturerate`), handler `ff_opus_dynamic_handler`.
- **Dependencies:** bytestream writer, `ff_alloc_extradata`, SDP fmtp parser.
- **Integration role:** Copies payload directly to packet; sets `pkt->duration` when parseable; init writes codec extradata.
- **Risks:** Extradata writer only supports mapping family 0 (mono/stereo); >2 channels rejected.
- **Study notes:** Duration calculation is RTP-side convenience, not full Opus parser.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_qcelp.c`
- **Purpose:** Depacketizes QCELP/PureVoice RTP with interleaving per RFC 2658.
- **Important symbols/config:** `frame_sizes[]`, `InterleavePacket`, `store_packet`/`return_stored_frame`, `next_data` stashing for wrapped groups.
- **Dependencies:** RTP iterative-return model (`buf==NULL` for queued frames), packet allocator.
- **Integration role:** Emits one immediate frame plus deferred frames from interleave groups; static PT 12.
- **Risks:** Complex wrap/miss handling can output blank frames; malformed interleave indices/lengths invalidate stream.
- **Study notes:** Good example of depacketizer-managed deinterleaving across RTP packets.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_qdm2.c`
- **Purpose:** Reconstructs QDM2 RTP subpackets into decoder superblocks, including in-band config/extradata.
- **Important symbols/config:** `qdm2_parse_config`, `qdm2_parse_subpacket`, `qdm2_restore_block`; `PayloadContext` caches by subpacket ID (`0x80` slots).
- **Dependencies:** endian helpers, extradata allocation, RTP packet scheduling semantics.
- **Integration role:** Starts with `codec_id=NONE`; switches to `AV_CODEC_ID_QDM2` after config subpacket arrives.
- **Risks:** Heavily stateful; out-of-sequence config drops queue; partial subpacket caching may lose data under packet loss.
- **Study notes:** Canonical example of in-band codec config delaying decoder init.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_qt.c`
- **Purpose:** Supports QuickTime-style RTP (`X-QT` / `X-QUICKTIME`) for audio/video with custom payload descriptors.
- **Important symbols/config:** `PayloadContext` stores reusable packet and frame split state; `qt_rtp_parse_packet` handles packing schemes 1 and 3.
- **Dependencies:** bitreader, AVIO read context, MOV parser hook (`ff_mov_read_stsd_entries`) for `sd` TLV.
- **Integration role:** Parses optional payload description to set timing/stream details, then emits complete frames or frame slices.
- **Risks:** Packet-specific info and split payload descriptors unsupported (`PATCHWELCOME`); many strict bounds checks.
- **Study notes:** Tight coupling with MOV internals for dynamic sample description parsing.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_rfc4175.c`
- **Purpose:** Depacketizes RFC 4175 raw video RTP (TR-03 style), mapping SDP sampling/depth/colorimetry to FFmpeg raw formats.
- **Important symbols/config:** `PayloadContext` format params plus frame buffer; `rfc4175_parse_fmtp`, `rfc4175_parse_format`, `rfc4175_handle_packet`.
- **Dependencies:** pixel format descriptors, image size validation, video-rate parser, dynamic frame allocation.
- **Integration role:** Assembles scanline fragments into full progressive/interlaced frames; finalizes on marker bit.
- **Risks:** Missing marker can force late finalize with warning; malformed line/offset/length can cause drops.
- **Study notes:** Includes advanced SDP color fields (`TCS`, `RANGE`, `colorimetry`) and bitpacked 10-bit path.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_svq3.c`
- **Purpose:** Depacketizes Sorenson SVQ3 RTP (`X-SV3V-ES`) with in-band config packets.
- **Important symbols/config:** `config_packet/start_packet/end_packet` flags in first byte; stores config as `"SEQH"+len+payload` extradata.
- **Dependencies:** dynamic AVIO buffer, packet finalizer.
- **Integration role:** Starts with `codec_id=NONE`, switches to `AV_CODEC_ID_SVQ3` once config packet received.
- **Risks:** Missing start/end fragments invalidates assembly; no recovery beyond dropping.
- **Study notes:** Another “in-band extradata gates decode start” pattern.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_vc2hq.c`
- **Purpose:** Depacketizes experimental RTP VC-2 HQ fragments into Dirac data units.
- **Important symbols/config:** `fill_parse_info_header`, sequence header/end-sequence handlers, frame fragment handler tracking `frame_nr`, `frame_size`, `last_unit_size`.
- **Dependencies:** Dirac parse codes/constants, dynamic AVIO reassembly.
- **Integration role:** Emits synthetic Dirac units (sequence, picture HQ, end sequence) from RTP payload parse codes.
- **Risks:** Strict size/timestamp/picture-number continuity; missing transform-params fragment yields invalid data.
- **Study notes:** Shows RTP adaptation that reconstructs codec-native unit headers, not only raw frame bytes.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_vp8.c`
- **Purpose:** Stateful VP8 RTP depacketizer with sequence-loss tolerance and keyframe recovery policy.
- **Important symbols/config:** `PayloadContext` tracks `sequence_ok/dirty`, `first_part_size`, `prev_seq`, `prev_pictureid`; `vp8_broken_sequence`, `vp8_need_keyframe`.
- **Dependencies:** VP8 payload descriptor parsing, dynamic AVIO buffer, RTP marker logic.
- **Integration role:** Reassembles partitions, may output corrupt-marked frame (`AV_PKT_FLAG_CORRUPT`) and request keyframe downstream.
- **Risks:** No/partial picture IDs complicate loss inference; lost first partition hard-breaks sequence.
- **Study notes:** Strong example of depacketizer-level resilience policy beyond strict drop-on-loss.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_vp9.c`
- **Purpose:** Experimental VP9 RTP depacketizer (draft-02 style), parsing payload descriptor extensions and assembling fragments.
- **Important symbols/config:** Required descriptor bits (`I,P,L,F,B,E,V`), optional PictureID/layer/ref/SS parsing; `vp9_handle_packet`.
- **Dependencies:** dynamic AVIO assembly; RTP marker checks.
- **Integration role:** Starts frame on `B`, finishes on `E`/marker and emits one packet per frame.
- **Risks:** Enforces `last_fragment == RTP marker`; multi-layer SS unsupported; many draft-era assumptions.
- **Study notes:** Parsing keeps many fields `av_unused`; mainly validation plus frame reassembly.

### `sources/multimedia/ffmpeg/libavformat/rtpdec_xiph.c`
- **Purpose:** Depacketizes RTP for Theora/Vorbis, including split payload reassembly and SDP packed-header parsing.
- **Important symbols/config:** `PayloadContext` (`ident`, fragment/split state), `xiph_handle_packet`, `parse_packed_headers`, `get_base128`.
- **Dependencies:** base64 decode, xiph lacing (`av_xiphlacing`), `ff_parse_fmtp`.
- **Integration role:** Uses SDP `configuration` to build codec extradata; enforces stream `ident`; supports fragmented and multi-packet RTP payloads.
- **Risks:** Settings with nonzero `tdt`/advanced modes are unsupported; config changes midstream return `PATCHWELCOME`.
- **Study notes:** Packed-header parser is key for decoder initialization correctness.

### `sources/multimedia/ffmpeg/libavformat/rtpenc.c`
- **Purpose:** Core RTP muxer: codec eligibility, stream init, RTP/RTCP header generation, codec-specific send dispatch.
- **Important symbols/config:** `RTPMuxContext` setup in `rtp_write_header`; `ff_rtp_send_data`; `rtcp_send_sr`; `rtp_write_packet` codec switch; options (`rtpflags`, `payload_type`, `ssrc`, `cname`, `seq`).
- **Dependencies:** many codec-specific senders (`ff_rtp_send_*`), NTP timing, AVOptions, mux framework.
- **Integration role:** Central output path for `ff_rtp_muxer`; handles timestamp base, sequence numbers, payload sizing, RTCP SR/BYE.
- **Risks:** Experimental codecs gated by `strict_std_compliance`; per-codec constraints (Opus multistream, iLBC block size, TS payload min) fail at header time.
- **Study notes:** `rtp_write_packet` is the main control point for packetizer behavior and flags (`latm`, `rfc2190`, etc.).

### `sources/multimedia/ffmpeg/libavformat/rtpenc.h`
- **Purpose:** Declares RTP mux context, flags, and packetizer function interfaces.
- **Important symbols/config:** `RTPMuxContext` fields for timing, RTCP stats, buffering, H264 NAL state; flag constants (`FF_RTP_FLAG_*`); `FF_RTP_FLAG_OPTS` macro.
- **Dependencies:** shared by `rtpenc.c` and all codec-specific RTP packetizer modules.
- **Integration role:** Contract surface for RTP sender modules and mux option wiring.
- **Risks:** Struct changes affect many modules; implicit invariants (e.g., `buf_ptr`, `max_payload_size`) are cross-file.
- **Study notes:** Good map of supported packetizer entry points.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_aac.c`
- **Purpose:** Packetizes AAC for RTP (MPEG4-GENERIC AU headers), with ADTS skip fallback.
- **Important symbols/config:** `ff_rtp_send_aac`, AU-header sizing (`max_au_headers_size`), frame aggregation/flush logic.
- **Dependencies:** `RTPMuxContext` buffering, endian helpers, `ff_rtp_send_data`.
- **Integration role:** Used by RTP muxer when codec is AAC and `latm` flag not set.
- **Risks:** Large frames are fragmented with constant AU-size signaling; assumes ADTS stripping when no extradata.
- **Study notes:** Demonstrates AU-header relocation before flush to pack only used header bytes.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_amr.c`
- **Purpose:** Packetizes AMR-NB/WB in octet-aligned RTP mode (RFC 3267).
- **Important symbols/config:** `ff_rtp_send_amr`, CMR/TOC handling, aggregation limit `max_frames_per_packet`.
- **Dependencies:** RTP mux buffering/timing and `ff_rtp_send_data`.
- **Integration role:** Muxer path for AMR codecs; appends speech payload sans first mode byte into packet body.
- **Risks:** Payload-size and delay thresholds trigger flush; incorrect frame formatting upstream will propagate.
- **Study notes:** TOC continuation bit (`0x80`) management is the key protocol detail.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_av1.c`
- **Purpose:** Packetizes AV1 OBUs into RTP per AV1 RTP v1.0, including aggregation headers and fragmentation.
- **Important symbols/config:** `ff_rtp_send_av1`, aggregation header flags (`AV1F_AGGR_HDR_*`), OBU filtering (drops TD/TILE_LIST/PADDING), optional sequence-header keyframe heuristic.
- **Dependencies:** AV1 RTP helpers (`rtp_av1.h` parse/write LEB), `RTPMuxContext` packet buffer/send API.
- **Integration role:** Called for AV1 codec in muxer; emits marker on frame end and tracks fragment continuation bits.
- **Risks:** Complex edge handling for mandatory size fields and small remaining space; malformed OBU sizes abort packetization.
- **Study notes:** Most algorithmically complex RTP packetizer in this set; worth step-through with crafted edge-case frames.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_chain.c`
- **Purpose:** Opens per-stream chained RTP mux contexts for muxers that output RTP sessions indirectly.
- **Important symbols/config:** `ff_rtp_chain_mux_open` builds new `AVFormatContext`, copies stream params/timing/flags, applies inherited `rtpflags`, opens PB (URL or dyn buf).
- **Dependencies:** `av_guess_format("rtp")`, `ff_rtp_get_payload_type`, IO open helpers, dictionary options.
- **Integration role:** Infrastructure layer to wrap existing streams into independent RTP outputs.
- **Risks:** Resource cleanup has multiple branches; payload type/codec constraints deferred to RTP muxer header write.
- **Study notes:** Important for multi-stream protocols that need one RTP mux per media stream.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_chain.h`
- **Purpose:** Header declaration for RTP chain mux open helper.
- **Important symbols/config:** `ff_rtp_chain_mux_open(...)` signature.
- **Dependencies:** `AVFormatContext`, `URLContext`.
- **Integration role:** Public internal API between muxing components.
- **Risks:** Signature drift would break callers.
- **Study notes:** Small, stable interface boundary.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_h261.c`
- **Purpose:** Packetizes H.261 into RTP/H.261 format (RFC 4587-like header usage).
- **Important symbols/config:** `RTP_H261_HEADER_SIZE`, `find_resync_marker_reverse`, `ff_rtp_send_h261` header fields and GOB-boundary split attempts.
- **Dependencies:** RTP mux context buffer/send.
- **Integration role:** Used when muxing H.261; writes 4-byte H.261 payload header per packet and sets marker on frame end.
- **Risks:** Known non-compliant behavior when packets cut outside GOB boundaries (warning emitted); experimental status enforced in muxer.
- **Study notes:** Split heuristic mirrors H.263-style reverse marker scan.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_h263.c`
- **Purpose:** Packetizes H.263 per RFC 4629.
- **Important symbols/config:** `ff_h263_find_resync_marker_reverse`, `ff_rtp_send_h263`; prepends 2-byte payload header, optional leading zero-zero omission.
- **Dependencies:** RTP mux buffer/send APIs.
- **Integration role:** Default H.263/H.263P mux path unless `rfc2190` flag selects alternate packetizer.
- **Risks:** Split heuristic may still cut suboptimally under tight payload limits.
- **Study notes:** Simple packetizer compared with RFC 2190 variant.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_h263_rfc2190.c`
- **Purpose:** Packetizes H.263 using RFC 2190 modes A/B with macroblock metadata assistance.
- **Important symbols/config:** `send_mode_a`, `send_mode_b`, `ff_rtp_send_h263_rfc2190`; parses frame header info and optional `AV_PKT_DATA_H263_MB_INFO` to align splits.
- **Dependencies:** bit put/get contexts, RTP mux context.
- **Integration role:** Enabled via `FF_RTP_FLAG_RFC2190`; used for legacy receivers and static payload type behavior.
- **Risks:** Without MB side data, split quality degrades; bit-alignment (`sbits/ebits`) handling is error-prone.
- **Study notes:** Deepest H.263 packetizer path; tightly coupled to encoder-provided MB info.

### `sources/multimedia/ffmpeg/libavformat/rtpenc_h264_hevc.c`
- **Purpose:** Shared RTP packetizer for H.264 and HEVC (single NAL, aggregation STAP-A/AP, FU-A/FU fragmentation).
- **Important symbols/config:** `flush_buffered`, `nal_send`, `ff_rtp_send_h264_hevc`; respects `FF_RTP_FLAG_H264_MODE0`; uses `nal_length_size` for MP4-style length-prefixed input.
- **Dependencies:** NAL parsing helpers (`ff_nal_find_startcode`, `ff_nal_mp4_find_startcode`), RTP send API.
- **Integration role:** Main mux path for H.264/HEVC codecs; controls aggregation efficiency vs compatibility.
- **Risks:** Mode0 forbids fragmentation fallback for oversized NALs (logs error); malformed NAL framing can truncate parsing.
- **Study notes:** Key place where Annex B vs avcC/hvcC input forms are normalized for RTP output.

