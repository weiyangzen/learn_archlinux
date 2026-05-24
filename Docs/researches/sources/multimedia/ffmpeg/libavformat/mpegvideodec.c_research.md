# Research: sources/multimedia/ffmpeg/libavformat/mpegvideodec.c

Source group: `group-023564-e3e7db6c9cb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/mpegtsenc.c`
- **Purpose**: Core MPEG-TS/M2TS muxer implementation; builds PSI/SI tables (PAT/PMT/SDT/NIT), packetizes PES into 188-byte TS packets, handles PCR pacing, and codec-specific TS signaling.
- **Important symbols/config**:
  - State structs: `MpegTSWrite`, `MpegTSService`, `MpegTSWriteStream`, `MpegTSSection`.
  - Timing constants: `PCR_TIME_BASE`, retransmit defaults (`PAT_RETRANS_TIME`, `SDT_RETRANS_TIME`, etc.).
  - Options/flags: `mpegts_flags` (`resend_headers`, `latm`, `system_b`, `nit`, `omit_rai`, etc.), `muxrate`, `pcr_period`, `tables_version`, `omit_video_pes_length`.
  - Entry points: `mpegts_init`, `mpegts_write_packet`, `mpegts_write_end`, `mpegts_deinit`, `mpegts_check_bitstream`.
- **Dependencies**: Heavy use of `libavutil` (CRC, opts, math), `libavcodec` helpers (startcodes, AC3 parser), and `libavformat` mux internals (`mux.h`, `internal.h`, `mpegts.h`).
- **Integration role**: Registers `ff_mpegts_muxer` and relies on generic mux pipeline (`mux.c`) for packet flow; auto-adds Annex-B BSFs for H.264/HEVC/VVC when needed.
- **Risks/edge cases**:
  - PMT section size pressure (`SECTION_LENGTH`): many streams/languages can overflow and truncate later streams.
  - Strict PID validity/collision checks can fail init for unusual stream IDs.
  - Timestamp/PCR correctness is sensitive (`dts < pcr` warning marks invalid TS).
  - Codec-specific descriptor logic (Opus mapping, DVB subtitle/teletext, ARIB caption profile) can degrade interoperability if metadata/extradata is unusual.
- **Study notes**: Best read path is `mpegts_init` → `mpegts_write_packet_internal` → `mpegts_write_pes` → PSI writers; then inspect codec descriptor branches in `mpegts_write_pmt`.

### `sources/multimedia/ffmpeg/libavformat/mpegvideodec.c`
- **Purpose**: Probe-only raw MPEG video demuxer wrapper (`FF_DEF_RAWVIDEO_DEMUXER`) with heuristic detection.
- **Important symbols/config**: `mpegvideo_probe`; start-code constants (`SEQ_START_CODE`, `PICTURE_START_CODE`, slice/PES IDs).
- **Dependencies**: `startcode.h` scanning (`avpriv_find_start_code`), raw demux macro infrastructure (`rawdec.h`).
- **Integration role**: Supplies confidence score so `.mpg`/raw MPEG video can be selected as input format.
- **Risks/edge cases**: Heuristic may misclassify short/corrupt buffers; sequence/slice order assumptions are strict.
- **Study notes**: Focus on score logic combining `seq/pic/slice` ratios and exclusion of pack/audio markers.

### `sources/multimedia/ffmpeg/libavformat/mpjpeg.c`
- **Purpose**: MIME multipart JPEG muxer (`multipart/x-mixed-replace`).
- **Important symbols/config**:
  - `MPJPEGContext { boundary_tag }`.
  - `mpjpeg_write_header`/`mpjpeg_write_packet` emit boundary + MIME headers + JPEG payload.
  - Option: `boundary_tag` (default `"ffmpeg"`).
- **Dependencies**: AVIO text/data writes, AVOption system.
- **Integration role**: Output format `ff_mpjpeg_muxer` for MJPEG-over-HTTP style streams.
- **Risks/edge cases**: Uses `%d` for `pkt->size`; assumes JPEG packet correctness from upstream.
- **Study notes**: Very small muxer; behavior is mostly boundary formatting.

### `sources/multimedia/ffmpeg/libavformat/mpjpegdec.c`
- **Purpose**: Multipart JPEG demuxer parsing MIME boundaries, headers, and JPEG body chunks.
- **Important symbols/config**:
  - `MPJPEGDemuxContext` fields: `boundary`, `searchstr`, `strict_mime_boundary`.
  - Header parsing helpers: `get_line`, `split_tag_value`, `parse_multipart_header`, `mpjpeg_get_boundary`.
  - Option: `strict_mime_boundary`.
- **Dependencies**: AVIO buffered reads/seekback (`ffio_ensure_seekback`), string utilities.
- **Integration role**: Input format `ff_mpjpeg_demuxer`; emits MJPEG packets with optional `Content-Length` handling.
- **Risks/edge cases**:
  - Boundary discovery fallback (`"--"`) can over-match malformed streams.
  - Content-Length parsing robustness depends on header correctness.
  - Boundary scanning with append/seekback can be fragile on odd transport behavior.
- **Study notes**: Trace `mpjpeg_read_packet`: boundary init → multipart header parse → fixed-size read or boundary scan path.

### `sources/multimedia/ffmpeg/libavformat/mpl2dec.c`
- **Purpose**: MPL2 subtitle demuxer using queued subtitle packets.
- **Important symbols/config**:
  - `MPL2Context` with `FFDemuxSubtitlesQueue`.
  - `mpl2_probe`, `read_ts`, `mpl2_read_header`.
  - Time base set to `1/10`.
- **Dependencies**: subtitle queue helpers (`subtitles.h`), line readers.
- **Integration role**: Input format `ff_mpl2_demuxer`; converts text lines with `[start][end]` into timestamped subtitle packets.
- **Risks/edge cases**: Open-ended/invalid ranges become `duration=-1`; malformed lines are skipped.
- **Study notes**: Probe requires first two lines to match MPL2-style timestamps (with optional BOM handling).

### `sources/multimedia/ffmpeg/libavformat/mpsubdec.c`
- **Purpose**: MPlayer `.sub` text subtitle demuxer with time/frame-based timing.
- **Important symbols/config**:
  - `TSBASE=10000000`.
  - `parse_line` parses two floating timestamps.
  - `mpsub_read_header` handles `FORMAT=<fps>` and accumulates `current_pts`.
- **Dependencies**: subtitle queue and chunk reading helpers, `AVBPrint`.
- **Integration role**: Input format `ff_mpsub_demuxer`; normalizes timestamps, inserts subtitle packets.
- **Risks/edge cases**:
  - Overflow checks around timestamp math are explicit and can reject odd files.
  - Timing mode switches based on `FORMAT=` line assumptions.
- **Study notes**: Notable optimization: computes `common_factor` gcd to reduce timestamp numerators.

### `sources/multimedia/ffmpeg/libavformat/msf.c`
- **Purpose**: Sony PS3 MSF audio demuxer.
- **Important symbols/config**:
  - `msf_probe` checks `"MSF"` and key header fields.
  - `msf_read_header` maps codec selector to PCM/ADPCM/ATRAC3/MP3.
  - For ATRAC3 codecs 4/5/6, synthesizes 14-byte extradata.
- **Dependencies**: demux internals, extradata allocator, audio frame duration helper.
- **Integration role**: Input format `ff_msf_demuxer`; fixed-size packet reads by `block_align` or channel-scaled default.
- **Risks/edge cases**: Unsupported codec returns `AVERROR_PATCHWELCOME`; channel/rate bounds validated.
- **Study notes**: Header offsets are fixed; packet sizing behavior depends strongly on parsed `block_align`.

### `sources/multimedia/ffmpeg/libavformat/msnwc_tcp.c`
- **Purpose**: Demux MSN webcam TCP stream carrying Mimic (`ML20`) video frames.
- **Important symbols/config**:
  - `HEADER_SIZE=24`; probe scans for struct signature and known resolutions.
  - Stream codec: `AV_CODEC_ID_MIMIC`, tag `ML20`.
  - Reader skips optional `"connected\r\n\r\n"` preamble.
- **Dependencies**: bytestream LE parsing, AVIO reads.
- **Integration role**: Input format `ff_msnwc_tcp_demuxer`; emits one video packet per header block with timestamp as pts/dts.
- **Risks/edge cases**: Assumes narrow resolution set (320x240 or 160x120); read-ahead byte logic is brittle if framing corrupts.
- **Study notes**: `read_header` and `read_packet` both depend on one-byte lookahead synchronization.

### `sources/multimedia/ffmpeg/libavformat/mspdec.c`
- **Purpose**: Microsoft Paint (MSP) image demuxer (single-stream video-like packets).
- **Important symbols/config**:
  - `MSPContext.packet_size`.
  - Probe validates signatures `"DanM"`/`"LinS"` and XOR checksum.
  - Codec selection: `RAWVIDEO` for DanM, `MSP2` otherwise.
- **Dependencies**: image buffer size helper, AVIO little-endian readers.
- **Integration role**: Input format `ff_msp_demuxer`; outputs keyframe packets, optionally appending MSP2 compressed body after row-size table.
- **Risks/edge cases**: Packet size and summed row lengths can reject malformed files; no timestamps (`AVFMT_NOTIMESTAMPS`).
- **Study notes**: MSP2 packet read is two-stage: per-row size table then appended payload.

### `sources/multimedia/ffmpeg/libavformat/mtaf.c`
- **Purpose**: Konami PS2 MTAF audio demuxer.
- **Important symbols/config**:
  - Probe checks `MTAF` and `HEAD` markers.
  - Reads `stream_count`, derives channels as `2 * stream_count`.
  - Fixed format: `AV_CODEC_ID_ADPCM_MTAF`, `sample_rate=48000`, `block_align=0x110 * channels/2`.
- **Dependencies**: channel layout utilities, AVIO seeks.
- **Integration role**: Input format `ff_mtaf_demuxer`; seeks to data offset `0x800` and returns fixed block packets.
- **Risks/edge cases**: Minimal validation beyond stream_count; hard-coded timing/layout assumptions.
- **Study notes**: Simple demuxer; most semantics delegated to ADPCM decoder.

### `sources/multimedia/ffmpeg/libavformat/mtv.c`
- **Purpose**: MTV container demuxer with interleaved raw RGB565 video and MP3 audio chunks.
- **Important symbols/config**:
  - `MTVDemuxContext` stores parsed header geometry/segment values.
  - Constants for subchunk sizes and padding.
  - Computes `full_segment_size` and `video_fps` from audio bitrate/subsegments.
- **Dependencies**: AVIO parsing, internal format context offsets, parser requirement for MP3 (`AVSTREAM_PARSE_FULL`).
- **Integration role**: Input format `ff_mtv_demuxer`; alternates audio and video packets based on current segment position.
- **Risks/edge cases**:
  - Several inferred values (width/height/fps) can be wrong for malformed headers.
  - Audio-less files not supported (`PATCHWELCOME`).
  - Marked FIXME for sanity checks.
- **Study notes**: Packet path branches on modulo arithmetic against segment boundaries.

### `sources/multimedia/ffmpeg/libavformat/musx.c`
- **Purpose**: Eurocom MUSX audio demuxer for multiple game-platform variants/versions.
- **Important symbols/config**:
  - Version-gated parsing (`201`, `10`, `6/5/4`).
  - Platform `type` drives codec/rate/channels/block align (PSX ADPCM or IMA DAT4).
  - Reads data `offset` and seeks directly to essence.
- **Dependencies**: AVIO parsing, assertions, demux internals.
- **Integration role**: Input format `ff_musx_demuxer`; emits fixed-size audio blocks.
- **Risks/edge cases**: Many unsupported type/coding combos return `PATCHWELCOME`; strict channel bounds to prevent overflow.
- **Study notes**: Keep a matrix of `(version,type,coding)` while studying; each branch sets full codec params.

### `sources/multimedia/ffmpeg/libavformat/mux.c`
- **Purpose**: Central libavformat muxing pipeline (format init, stream validation, timestamp handling, interleaving, BSF insertion, packet write/trailer flow).
- **Important symbols/config**:
  - Initialization: `avformat_alloc_output_context2`, `init_muxer`, `avformat_init_output`, `avformat_write_header`.
  - Write path: `av_write_frame`, `av_interleaved_write_frame`, `write_packets_common`, `write_packet`, `av_write_trailer`.
  - Interleaving: `ff_interleave_add_packet`, `ff_interleave_packet_per_dts`, `ff_interleave_packet_passthrough`.
  - TS logic: `init_pts`, `handle_avoid_negative_ts`, packet duration guessing.
- **Dependencies**: `mux.h`, `avformat_internal.h`, packet/BSF APIs, internal stream structs (`FFStream`, `FFFormatContext`).
- **Integration role**: Shared engine used by nearly all muxers, including `mpegtsenc.c` and `mpjpeg.c`.
- **Risks/edge cases**:
  - Strict dts/pts monotonicity and codec-tag validation can fail user pipelines.
  - Negative timestamp compensation depends on interleaving quality.
  - BSF auto-insertion can alter packet behavior unexpectedly if caller assumptions are weak.
- **Study notes**: Read control flow in order: `avformat_write_header` → `av_*write_frame` → interleaver → `write_packet` → `av_write_trailer`.

### `sources/multimedia/ffmpeg/libavformat/mux.h`
- **Purpose**: Internal muxer interface/contract and shared helpers.
- **Important symbols/config**:
  - `FFOutputFormat` with internal callbacks (`init`, `write_packet`, `interleave_packet`, `deinit`, `check_bitstream`, etc.).
  - Internal flags: `FF_OFMT_FLAG_ALLOW_FLUSH`, `FF_OFMT_FLAG_MAX_ONE_OF_EACH`, `FF_OFMT_FLAG_ONLY_DEFAULT_CODECS`.
  - API helpers declarations: interleaving, timestamp offset query, chained write, output open, metadata time parsing.
- **Dependencies**: `avformat.h`, packet/frame types.
- **Integration role**: Glue between public `AVOutputFormat` and libavformat internals.
- **Risks/edge cases**: Misunderstanding flush semantics (`write_packet(NULL)`) or stream-type restriction flags causes muxer bugs.
- **Study notes**: Treat as behavior spec for implementing new muxers.

### `sources/multimedia/ffmpeg/libavformat/mux_utils.c`
- **Purpose**: Utility functions used by muxing layer.
- **Important symbols/config**:
  - `avformat_query_codec` default capability logic.
  - `ff_format_shift_data` for in-place file data shifting via reopened read handle.
  - `ff_format_output_open`, creation-time metadata parse/normalize helpers.
- **Dependencies**: AVIO open/close and metadata/time parsing utilities.
- **Integration role**: Support functions called by muxer setup and format-specific code.
- **Risks/edge cases**: `ff_format_shift_data` requires seekable, reopenable output; failures can break metadata/header rewrite workflows.
- **Study notes**: `avformat_query_codec` behavior depends on `FFOutputFormat` flags and codec tags.

### `sources/multimedia/ffmpeg/libavformat/mvdec.c`
- **Purpose**: Silicon Graphics Movie (`.mv`) demuxer for version 2 and v3-style metadata-table variants.
- **Important symbols/config**:
  - `MvContext` tracks stream counts, round-robin packet scheduling, per-stream frame indices.
  - Parsing helpers: `var_read_*`, `read_table`, `read_index`, `parse_global_var`/`parse_audio_var`/`parse_video_var`.
  - Supports several SGI video codings (`MVC1`, raw ABGR/ARGB, SGIRLE, MJPEG, MVC2) and PCM audio path.
- **Dependencies**: metadata dict, rational conversion, index APIs.
- **Integration role**: Input format `ff_mv_demuxer`; uses index tables to seek/read alternating stream packets.
- **Risks/edge cases**:
  - Multi-audio/video support intentionally limited (`PATCHWELCOME`).
  - Unknown vars/compressions are tolerated with sample requests but may yield incomplete decode params.
  - Packet scheduler returns `EAGAIN` when one stream exhausted before others.
- **Study notes**: Distinguish the two header formats early (`version==2` vs table-based variant).

### `sources/multimedia/ffmpeg/libavformat/mvi.c`
- **Purpose**: Motion Pixels MVI demuxer with alternating audio/video packet extraction.
- **Important symbols/config**:
  - `MviDemuxContext` holds adaptive integer reader (`avio_rl16`/`avio_rl24`) and fractional audio pacing (`MVI_FRAC_BITS`).
  - `read_header` validates version/player and computes per-frame audio budget.
  - `read_packet` alternates between audio chunk and stored `video_frame_size`.
- **Dependencies**: channel layout defaults, demux internals.
- **Integration role**: Input format `ff_mvi_demuxer`; emits stream 0 audio (`PCM_U8`) and stream 1 video (`MOTIONPIXELS`).
- **Risks/edge cases**: Several overflow guards in audio counter math; invalid `audio_data_size/frames_count` rejected.
- **Study notes**: The key mechanism is fixed-point accumulation for distributing total audio bytes across video frames.

### `sources/multimedia/ffmpeg/libavformat/mxf.c`
- **Purpose**: MXF shared constants/tables and mapping helpers (not full demux/mux logic).
- **Important symbols/config**:
  - UL tables: data definition, codec ULs, pixel format ULs, codec tag ULs, color primaries/TRC/space ULs.
  - Pixel layout map and decoder: `ff_mxf_decode_pixel_layout`.
  - Content package rate map and helper: `ff_mxf_get_content_package_rate`.
- **Dependencies**: `mxf.h`, codec/pixfmt enums.
- **Integration role**: Shared lookup layer used by MXF demuxer/muxer code paths for standards mapping.
- **Risks/edge cases**: Mapping coverage is finite; unknown ULs fall through to unspecified/none and may reduce fidelity.
- **Study notes**: This file is primarily a standards mapping database; verify `matching_len` semantics when debugging UL matches.

### `sources/multimedia/ffmpeg/libavformat/mxf.h`
- **Purpose**: MXF shared types, enums, macros, and extern declarations.
- **Important symbols/config**:
  - Core types: `UID`, `KLVPacket`, `MXFCodecUL`, `MXFContentPackageRate`.
  - Metadata set enums (`MXFMetadataSetType`), wrapping enums, mastering display UL macros.
  - Debug/printing macros (`PRIxUID`, `UID_ARG`, `PRINT_KEY`).
- **Dependencies**: `libavutil` log/pixfmt/rational/uuid.
- **Integration role**: Contract header for MXF parser/writer modules.
- **Risks/edge cases**: Debug macros compile differently under `DEBUG`; careless UID formatting/use can hinder diagnostics.
- **Study notes**: Use this as the reference for UL-related constants and structure semantics before diving into MXF parser code.

