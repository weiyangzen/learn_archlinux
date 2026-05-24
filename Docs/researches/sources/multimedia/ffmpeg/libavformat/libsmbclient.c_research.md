# Research: sources/multimedia/ffmpeg/libavformat/libsmbclient.c

Source group: `group-023559-4214ff24290f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/lc3.c`
- **Purpose:** Implements LC3 container demuxer and muxer (`.lc3`) per Bluetooth/ETSI bitstream file format.
- **Key symbols/config:** `check_frame_length()`, `LC3DemuxContext`, `lc3_read_probe/header/packet`, `lc3_write_header/packet`, `ff_lc3_demuxer`, `ff_lc3_muxer`.
- **Dependencies:** `avio`, `avformat` stream APIs, packet helpers, `ff_alloc_extradata`, internal DTS tracking (`ffstream(st)->cur_dts`).
- **Integration role:** Bridges LC3 elementary frames to FFmpeg stream model; stores frame params in `codecpar->extradata` (frame_us/ep/hr).
- **Risks/study notes:** Strict sample-rate/frame-duration validation; muxer requires `extradata_size >= 6`; duration/end-DTS logic includes codec delay heuristic (special case for 7.5ms).

### `sources/multimedia/ffmpeg/libavformat/lcevc.c`
- **Purpose:** Helper logic for writing/parsing LCEVC decoder configuration (`lvcc`) for muxers (not a standalone demuxer).
- **Key symbols/config:** `write_nalu()`, `ff_lcvec_parse_config_record()`, `ff_isom_write_lvcc()`.
- **Dependencies:** H264/5 packet splitter (`ff_h2645_packet_split`), bit/bytestream parsing, LCEVC NAL constants/tables from `libavcodec`.
- **Integration role:** Converts Annex-B-like LCEVC NAL payloads into MP4-style configuration record and extracts profile/level/chroma/bitdepth/resolution.
- **Risks/study notes:** Returns `AVERROR_PATCHWELCOME` for `payload_size_type == 6`; careful handling of emulation-prevention skipped bytes; requires both sequence/config blocks (`sc` and `gc`) for validity.

### `sources/multimedia/ffmpeg/libavformat/lcevc.h`
- **Purpose:** Public internal header for LCEVC configuration record helpers in `libavformat`.
- **Key symbols/config:** `LCEVCDecoderConfigurationRecord`, `ff_isom_write_lvcc()`, `ff_lcvec_parse_config_record()`.
- **Dependencies:** `avio.h`, fixed-width integer types.
- **Integration role:** Shared contract between muxers and `lcevc.c` helper code.
- **Risks/study notes:** Typo-like naming asymmetry (`lcvec` in function name) is part of current API surface; changes would ripple callers.

### `sources/multimedia/ffmpeg/libavformat/lcevctab.c`
- **Purpose:** Re-exports LCEVC tables into `libavformat` by directly including codec-side table C file.
- **Key symbols/config:** `#include "libavcodec/lcevctab.c"`.
- **Dependencies:** Tight build-time coupling to `libavcodec` internal table implementation.
- **Integration role:** Makes resolution/type lookup data available to format-layer helpers.
- **Risks/study notes:** Unusual `.c` inclusion pattern; table definition changes in codec layer directly affect format layer ABI/behavior.

### `sources/multimedia/ffmpeg/libavformat/libamqp.c`
- **Purpose:** URLProtocol for AMQP 0-9-1 transport (`amqp://`) for packetized read/write.
- **Key symbols/config:** `AMQPContext`, options (`pkt_size`, `exchange`, `routing_key`, `connection_timeout`, `delivery_mode`), `ff_libamqp_protocol`.
- **Dependencies:** RabbitMQ C client (`amqp.h`, `amqp_tcp_socket.h`), FFmpeg network wait helpers.
- **Integration role:** Treats AMQP messages as media packets; supports producer (publish) and consumer (queue bind/consume) modes.
- **Risks/study notes:** Message truncation on small buffers (`pkt_size_overflow` warning); several failures mapped to generic `AVERROR_EXTERNAL`; auth/vhost parsing relies on URL encoding/decoding.

### `sources/multimedia/ffmpeg/libavformat/libavformat.v`
- **Purpose:** Version script controlling exported symbols for shared `libavformat`.
- **Key symbols/config:** `LIBAVFORMAT_MAJOR` block, `global: av*; local: *;`.
- **Dependencies:** Linker support for symbol version scripts.
- **Integration role:** Exposes `av*` API, hides everything else.
- **Risks/study notes:** Accidental non-`av*` public API exposure is prevented; renaming public symbols must respect this pattern.

### `sources/multimedia/ffmpeg/libavformat/libgme.c`
- **Purpose:** Demuxer using Game Music Emu to synthesize tracker/chiptune formats into PCM.
- **Key symbols/config:** `GMEContext`, options (`track_index`, `sample_rate`, `max_size`), `ff_libgme_demuxer`.
- **Dependencies:** `gme/gme.h`, FFmpeg demux/metadata APIs.
- **Integration role:** Fully buffers input, initializes emulator, outputs stereo `PCM_S16` packets.
- **Risks/study notes:** Entire file loaded into memory; `max_size` guard can fail on larger inputs; seek function appears logically inverted (`if (!gme_seek(...)) return AVERROR_EXTERNAL`) and is worth re-checking.

### `sources/multimedia/ffmpeg/libavformat/libmodplug.c`
- **Purpose:** Demuxer using libmodplug for module formats, optional synthetic video telemetry stream.
- **Key symbols/config:** `ModPlugContext`; many DSP options; `video_stream*` options and `video_stream_expr`; `ff_libmodplug_demuxer`.
- **Dependencies:** `libmodplug`, expression evaluator (`av_expr_*`), subtitle-like metadata dict use.
- **Integration role:** Decodes module audio to PCM S16LE; optionally interleaves XBIN video packets containing tracker state text/color.
- **Risks/study notes:** Full-buffer input with size cap; probe is extension-based (weak); expression-based per-cell rendering can be CPU-heavy.

### `sources/multimedia/ffmpeg/libavformat/libopenmpt.c`
- **Purpose:** Demuxer using libopenmpt for tracker modules, outputting float PCM.
- **Key symbols/config:** `OpenMPTContext`, options (`sample_rate`, `layout`, `subsong`), compatibility shims for older libopenmpt APIs.
- **Dependencies:** `libopenmpt` (version-gated APIs), channel layout utilities.
- **Integration role:** Reads entire file, creates module instance, exposes metadata/subsong selection, emits interleaved float packets.
- **Risks/study notes:** Supports only 1/2/4 channels in packet reader switch; full-file buffering; probe behavior differs by libopenmpt version.

### `sources/multimedia/ffmpeg/libavformat/librist.c`
- **Purpose:** URLProtocol for RIST reliable transport (`rist://`).
- **Key symbols/config:** `RISTContext`, options (`rist_profile`, `buffer_size`, `fifo_size`, encryption/secret, `pkt_size`), `ff_librist_protocol`.
- **Dependencies:** `librist`, FFmpeg network framework.
- **Integration role:** Sender/receiver endpoint integration with FFmpeg AVIO.
- **Risks/study notes:** Encrypted mode requires secret validation; overflow flag handling can be fatal unless `overrun_nonfatal`; many errors collapsed to `AVERROR_EXTERNAL`.

### `sources/multimedia/ffmpeg/libavformat/librtmp.c`
- **Purpose:** URLProtocol adapters for librtmp (`rtmp`, `rtmpt`, `rtmpe`, `rtmpte`, `rtmps`).
- **Key symbols/config:** `LibRTMPContext`, many `rtmp_*` AVOptions, shared `rtmp_open/read/write/seek/pause`.
- **Dependencies:** `librtmp`, optional socket `setsockopt` for send buffer.
- **Integration role:** Builds a librtmp option string from FFmpeg options and delegates transport/control operations.
- **Risks/study notes:** Mutates `rtmp_conn` tokenization in-place; error mapping is coarse (`AVERROR_UNKNOWN` in several paths); URL/options composition bugs can be subtle.

### `sources/multimedia/ffmpeg/libavformat/libsmbclient.c`
- **Purpose:** URLProtocol for SMB/CIFS file and directory operations via `libsmbclient`.
- **Key symbols/config:** `LIBSMBContext`, options (`timeout`, `truncate`, `workgroup`), supports open/read/write/seek/delete/move/dir listing.
- **Dependencies:** `libsmbclient`, FFmpeg directory entry helpers.
- **Integration role:** Network filesystem backend for AVIO.
- **Risks/study notes:** Auth callback intentionally empty (expects creds in URL); global/context init sequence is fragile; metadata/stat retrieval can fail partially.

### `sources/multimedia/ffmpeg/libavformat/libsrt.c`
- **Purpose:** URLProtocol for SRT transport (`srt://`) with extensive socket tuning.
- **Key symbols/config:** `SRTContext`, large AVOption surface (latency, crypto, mode, congestion, buffers, streamid, transtype), pre/post option setters.
- **Dependencies:** Haivision SRT library, epoll-style waiting via SRT API.
- **Integration role:** Connection setup (caller/listener/rendezvous), timeout-aware nonblocking IO, maps SRT socket to FFmpeg AVIO.
- **Risks/study notes:** Complex option interaction and version-gated sockopts; retries across resolved addresses; unit conversions (usec/ms) are easy misconfiguration points.

### `sources/multimedia/ffmpeg/libavformat/libssh.c`
- **Purpose:** URLProtocol for SFTP over libssh (`sftp://`) including file and directory ops.
- **Key symbols/config:** `LIBSSHContext`, options (`timeout`, `truncate`, `private_key`), layered setup (`session` -> auth -> `sftp`).
- **Dependencies:** `libssh` and `libssh/sftp`.
- **Integration role:** Remote file IO backend with move/delete/list support.
- **Risks/study notes:** Host key verification logic is not visible here (potential trust-policy concern); auth fallback order (pubkey then password); cross-host rename explicitly rejected.

### `sources/multimedia/ffmpeg/libavformat/libzmq.c`
- **Purpose:** URLProtocol for ZeroMQ PUB/SUB packet transport (`zmq:`).
- **Key symbols/config:** `ZMQContext`, option `pkt_size`, poll/wait timeout helpers, `ff_libzmq_protocol`.
- **Dependencies:** `libzmq`, FFmpeg interrupt/time helpers.
- **Integration role:** Maps AVIO read/write to ZMQ subscribe/publish sockets.
- **Risks/study notes:** Requires `zmq:` prefix parsing; PUB/SUB semantics imply no delivery guarantees/history; warns/truncates when receive buffer too small.

### `sources/multimedia/ffmpeg/libavformat/lmlm4.c`
- **Purpose:** Demuxer for Linux Media Labs MPEG-4 capture format (`lmlm4`).
- **Key symbols/config:** frame type constants, `lmlm4_probe`, dual-stream setup (video MPEG4 + audio MP2), packet header parsing/padding.
- **Dependencies:** low-level `avio` and packet APIs.
- **Integration role:** Splits interleaved framed records into FFmpeg audio/video packets.
- **Risks/study notes:** Hard-coded assumptions and limited format support (as noted in file comment); invalid frame type/size handling is strict.

### `sources/multimedia/ffmpeg/libavformat/loasdec.c`
- **Purpose:** Raw LOAS/LATM AAC demuxer.
- **Key symbols/config:** `LOAS_SYNC_WORD`, `loas_probe`, `ff_loas_demuxer` using `ff_raw_read_partial_packet`.
- **Dependencies:** raw demux framework (`rawdec.h`), AAC LATM codec ID.
- **Integration role:** Lightweight framing/probing for AAC-LATM streams.
- **Risks/study notes:** Probe heuristic based on repeated sync framing; relies on parser (`AVSTREAM_PARSE_FULL_RAW`) for deeper structure.

### `sources/multimedia/ffmpeg/libavformat/log2_tab.c`
- **Purpose:** Re-exports log2 lookup table into libavformat by C inclusion.
- **Key symbols/config:** `#include "libavutil/log2_tab.c"`.
- **Dependencies:** `libavutil` table implementation.
- **Integration role:** Shared utility table availability for format code that may need it.
- **Risks/study notes:** Same coupling caveat as other included `.c` table wrappers.

### `sources/multimedia/ffmpeg/libavformat/lrc.c`
- **Purpose:** Shared LRC metadata key conversion table.
- **Key symbols/config:** `ff_lrc_metadata_conv` mapping short tags (`ti`, `ar`, etc.) to canonical keys.
- **Dependencies:** `metadata.h`, `lrc.h`.
- **Integration role:** Used by both LRC demuxer and muxer to normalize metadata direction.
- **Risks/study notes:** Only maps known tags; unknown tags pass through elsewhere.

### `sources/multimedia/ffmpeg/libavformat/lrc.h`
- **Purpose:** Header exposing LRC metadata conversion table.
- **Key symbols/config:** `extern const AVMetadataConv ff_lrc_metadata_conv[];`.
- **Dependencies:** `metadata.h`.
- **Integration role:** Minimal shared interface between `lrc.c`, `lrcdec.c`, `lrcenc.c`.
- **Risks/study notes:** Stable shared symbol; changes affect both encode/decode metadata handling.

### `sources/multimedia/ffmpeg/libavformat/lrcdec.c`
- **Purpose:** Demuxer for LRC lyrics files into timed text subtitle packets.
- **Key symbols/config:** `LRCContext` with subtitle queue, timestamp parsing helpers (`read_ts`, `count_ts`), `offset` metadata handling.
- **Dependencies:** subtitle queue utilities (`ff_subtitles_queue_*`), metadata conversion.
- **Integration role:** Parses lines into one or multiple timestamped subtitle packets; outputs `AV_CODEC_ID_TEXT`.
- **Risks/study notes:** Parsing is permissive and line-based; malformed bracket/timestamp lines may be skipped; `offset` can shift to negative PTS.

### `sources/multimedia/ffmpeg/libavformat/lrcenc.c`
- **Purpose:** Muxer for LRC subtitles from text/subrip packets.
- **Key symbols/config:** `LRCSubtitleContext.precision`, `lrc_write_header`, `lrc_write_packet`, option `precision` (1..6).
- **Dependencies:** metadata conversion helpers, creation-time standardization.
- **Integration role:** Emits metadata headers then timestamped lyric lines; supports negative timestamps.
- **Risks/study notes:** Warns if subtitle text starts with `[` (can conflict with LRC syntax); mutates metadata values to remove CR/LF in place.

### `sources/multimedia/ffmpeg/libavformat/luodatdec.c`
- **Purpose:** Demuxer for CCTV DAT variant (`luodat`).
- **Key symbols/config:** signature checks in probe, headerless mode (`AVFMTCTX_NOHEADER`), per-packet stream discovery by `stream_id`.
- **Dependencies:** `avio_internal`, H.264 codec ID assumption.
- **Integration role:** Reads packetized records and dynamically creates video streams.
- **Risks/study notes:** Assumes H.264 payload; warns when embedded `index` exceeds `nb_streams`; minimal validation beyond magic and packet sizes.

### `sources/multimedia/ffmpeg/libavformat/lvfdec.c`
- **Purpose:** Demuxer for LVF container with up to 2 streams.
- **Key symbols/config:** `lvf_probe`, `lvf_read_header` parsing `00fm`/`01fm` chunks, `lvf_read_packet` parsing `00dc`/`01wb`.
- **Dependencies:** RIFF codec tag maps (`ff_codec_bmp_tags`, `ff_codec_wav_tags`).
- **Integration role:** Initializes video/audio streams from chunk descriptors and emits timestamped packets.
- **Risks/study notes:** Explicitly rejects `nb_streams > 2` (`PATCHWELCOME`); relies on magic IDs and fixed chunk semantics.

### `sources/multimedia/ffmpeg/libavformat/lxfdec.c`
- **Purpose:** Demuxer for Leitch LXF broadcast streams.
- **Key symbols/config:** sync ident `LEITCH\0`, header checksum, `get_packet_header`, `lxf_tags`, dynamic audio codec selection by bit depth.
- **Dependencies:** bytestream helpers, codec tag mapping, parser flags.
- **Integration role:** Parses packet headers, maps packet type to video/audio stream, sets timebase heuristics (PAL/NTSC from audio samples).
- **Risks/study notes:** Complex header logic with version differences; checksum errors logged but not fatal; unsupported PCM packing/bitdepth returns `PATCHWELCOME`.

### `sources/multimedia/ffmpeg/libavformat/m4vdec.c`
- **Purpose:** Raw MPEG-4 video demuxer/probe (`.m4v`).
- **Key symbols/config:** `mpeg4video_probe` counts start-code patterns (`VOP`, `VOL`, `VO`, reserved codes); macro-generated demuxer via `FF_DEF_RAWVIDEO_DEMUXER2`.
- **Dependencies:** raw video demux framework.
- **Integration role:** Supplies confidence-based probing for elementary MPEG-4 visual streams.
- **Risks/study notes:** Heuristic probe can produce lower-confidence matches on nonconforming streams; no container metadata.

### `sources/multimedia/ffmpeg/libavformat/matroska.c`
- **Purpose:** Shared Matroska/WebM static data tables.
- **Key symbols/config:** `ff_mkv_codec_tags`, `ff_webm_codec_tags`, `ff_mkv_metadata_conv`, `ff_matroska_video_stereo_mode`.
- **Dependencies:** `matroska.h` types and codec IDs.
- **Integration role:** Canonical mapping layer reused by Matroska mux/demux code.
- **Risks/study notes:** Tag tables must stay in sync with encoder-side additional tag lists (comment notes this); duplicate codec-string mappings intentionally supported.

### `sources/multimedia/ffmpeg/libavformat/matroska.h`
- **Purpose:** Core Matroska/EBML constants, enums, mappings, and shared declarations.
- **Key symbols/config:** exhaustive EBML/Matroska element IDs, track/content enums, stereo mapping macro, metadata keys for WebM DASH manifest.
- **Dependencies:** `libavcodec/codec_id.h`, `metadata.h`.
- **Integration role:** Central schema contract for Matroska parsers/muxers in libavformat.
- **Risks/study notes:** Large protocol surface; incorrect IDs/enums cause cross-component breakage; stereo mapping macro is critical shared logic for 3D metadata interpretation.

