# Research: sources/multimedia/ffmpeg/libavformat/avformat.c

Source group: `group-023546-9135901dafb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/asfdec_o.c`
- **Purpose:** ASF object-based demuxer (`ff_asf_o_demuxer`) that parses ASF headers/objects, stream properties, metadata, and packet payloads into FFmpeg packets.
- **Important symbols/config:** `ASFContext`, `ASFStream`, `ASFPacket`; `GUIDParseTable gdef[]` drives GUID-to-handler dispatch; packet-state enum (`PARSE_PACKET_HEADER`, `READ_SINGLE`, `READ_MULTI`, `READ_MULTI_SUB`); constants like `ASF_MAX_STREAMS`, `ASF_STREAM_NUM`.
- **Dependencies:** `asf.h`, `asfcrypt.h`, RIFF/BMP/WAV helpers, language conversion (`avlanguage.h`), FFmpeg I/O (`AVIOContext`) and chapter/index APIs.
- **Integration role:** Handles ASF ingest end-to-end: header parse (`asf_read_header`), packet extraction (`asf_read_packet`), index/seek (`asf_read_simple_index`, `asf_read_seek`, `asf_read_timestamp`), metadata propagation to global and per-stream dictionaries.
- **Risks:** Complex malformed-input surface (size math, recursive unknown subobject parsing, mixed/subpayload state transitions); off-by-one risk in stream lookup loop (`for (i = 0; i <= asf->nb_streams; i++)`); many seek/align corrections indicate fragile container edge cases.
- **Study notes:** Trace flow: `find_guid` -> object readers -> `asf_read_data`; then packet loop `asf_read_packet_header` + `asf_read_payload`; verify interplay of `preroll`, DTS adjustment, deinterleave, and keyframe/index creation.

### `sources/multimedia/ffmpeg/libavformat/asfenc.c`
- **Purpose:** ASF muxer and ASF stream muxer (`ff_asf_muxer`, `ff_asf_stream_muxer`) with packetization, headers, optional markers, and simple index writing.
- **Important symbols/config:** `ASFContext` (mux state, index memory, packet assembly buffer), payload/header size macros, `PREROLL_TIME`, AVOption `packet_size` (100..65536).
- **Dependencies:** ASF GUID/constants (`asf.h`), WAV/BMP header writers, codec descriptors, language conversion, dynamic AVIO buffers.
- **Integration role:** Builds ASF header/object graph (`asf_write_header1`), fragments packets (`put_frame`/`flush_packet`), updates keyframe-second index (`update_index`), finalizes by rewriting header/trailer/index for seekable outputs.
- **Risks:** Heavy dependence on exact byte-size bookkeeping; streamed vs seekable paths diverge; timestamp bounds checks are strict; index memory growth and packet count math must stay consistent.
- **Study notes:** Start with packet assembly pipeline (`put_payload_header`/`put_frame`/`flush_packet`), then inspect header rewrite logic in `asf_write_trailer` and `asf_write_header1`.

### `sources/multimedia/ffmpeg/libavformat/assdec.c`
- **Purpose:** SSA/ASS subtitle demuxer (`ff_ass_demuxer`) parsing text script into subtitle packets plus ASS header extradata.
- **Important symbols/config:** `ASSContext` with `FFDemuxSubtitlesQueue`; `read_dialogue()` parses `Dialogue:` timing/layer/readorder; probe checks `[Script Info]`.
- **Dependencies:** subtitle queue helpers (`subtitles.h`), text reader helpers, `AVBPrint`.
- **Integration role:** Non-dialogue lines are preserved in stream extradata; dialogue events become timed packets (`pts`/`duration`) for subtitle decoding pipeline.
- **Risks:** Relies on tolerant line parsing/`sscanf`; intentionally drops `duration <= 0` events from packet output; parsing quirks can shift content between extradata and events.
- **Study notes:** Validate how readorder/layer/text payload is rewritten (`"%u,%d,%s"`) and how queue finalization affects seek behavior.

### `sources/multimedia/ffmpeg/libavformat/assenc.c`
- **Purpose:** SSA/ASS subtitle muxer (`ff_ass_muxer`) that reconstructs script text and preserves event order via ReadOrder caching.
- **Important symbols/config:** `ASSContext` with linked-list dialogue cache; AVOption `ignore_readorder`; `ssa_mode` toggles `Marked=` vs `Layer`.
- **Dependencies:** AVIO text writers, stream extradata handling, FFmpeg options.
- **Integration role:** Writes header/extradata sections, converts packet timing to ASS timestamps, sorts/flushes dialogues, appends preserved trailer.
- **Risks:** Ordering correctness depends on cache logic (`insert_dialogue`, `purge_dialogues`); out-of-order inputs may delay output or emit warnings; timestamp clamped to ASS max (`9:59:59.99`).
- **Study notes:** Focus on how muxer expects packet payload format (`readorder,layer,text`) and how `ignore_readorder` changes determinism vs latency.

### `sources/multimedia/ffmpeg/libavformat/ast.c`
- **Purpose:** Shared AST format codec-tag mapping.
- **Important symbols/config:** `ff_codec_ast_tags[]`, `ff_ast_codec_tags_list[]`.
- **Dependencies:** `codec_id.h`, `internal.h`.
- **Integration role:** Central tag table used by AST muxer/demuxer for codec ID translation.
- **Risks:** Minimal; wrong tag table impacts both read/write compatibility.
- **Study notes:** Cross-check with `astdec.c`/`astenc.c` expectations (currently ADPCM_AFC + PCM_S16BE_PLANAR tags).

### `sources/multimedia/ffmpeg/libavformat/ast.h`
- **Purpose:** Public internal header exporting AST codec tag tables.
- **Important symbols/config:** extern declarations for `ff_codec_ast_tags` and list.
- **Dependencies:** `avformat.h`, `internal.h`.
- **Integration role:** Interface contract between shared AST tag definition and AST mux/demux implementations.
- **Risks:** ABI/internal linkage mismatch if declarations diverge from `ast.c`.
- **Study notes:** Simple glue; verify include usage in AST files.

### `sources/multimedia/ffmpeg/libavformat/astdec.c`
- **Purpose:** AST audio demuxer (`ff_ast_demuxer`) for `STRM`/`BLCK` chunked files.
- **Important symbols/config:** `ast_probe`, `ast_read_header`, `ast_read_packet`; channel-layout mapping for 2/4 channels; duration/sample-rate validation.
- **Dependencies:** AST tag table, channel layout utilities, FFmpeg demux API.
- **Integration role:** Parses AST header into one audio stream and emits block payload packets from `BLCK` chunks.
- **Risks:** Strict format assumptions (16-bit depth only, chunk type must be `BLCK`); unknown chunks treated as invalid data.
- **Study notes:** Confirm endian handling (`RL32` for chunk ID, `RB*` for most header fields) and per-channel size multiplication safety checks.

### `sources/multimedia/ffmpeg/libavformat/astenc.c`
- **Purpose:** AST muxer (`ff_ast_muxer`) for PCM_S16BE_PLANAR output with optional loop metadata.
- **Important symbols/config:** `ASTMuxContext` (`loopstart`, `loopend`, first block size, offsets); AVOptions `loopstart`, `loopend` in ms; `CHECK_LOOP` macro.
- **Dependencies:** AST tags, FFmpeg mux and AVIO internals.
- **Integration role:** Writes AST header placeholders, emits `BLCK` chunks per packet, patches sample count/loop points/file size in trailer when seekable.
- **Risks:** Only limited codec support (AFC explicitly unimplemented); sample-count formula assumes PCM planar/block-align semantics; loop bounds can be clipped/ignored.
- **Study notes:** Verify trailer patch offsets and loop flag write path for correctness on non-seekable vs seekable outputs.

### `sources/multimedia/ffmpeg/libavformat/async.c`
- **Purpose:** `async:` input protocol wrapper with background prefetch and short-seek support via ring buffer.
- **Important symbols/config:** `AsyncContext` (thread, condvars, seek request flags, logical position), `RingBuffer`, capacities (`BUFFER_CAPACITY`, `READ_BACK_CAPACITY`), `SHORT_SEEK_THRESHOLD`.
- **Dependencies:** URL protocol API (`ffurl_*`), `AVFifo`, pthreads, interrupt callback plumbing.
- **Integration role:** Decouples producer (background thread reading inner URL) from consumer (foreground `url_read/url_seek`), enabling smoother reads and local seek-back/seek-forward within buffered window.
- **Risks:** Concurrency complexity (mutex/condition sequencing), potential deadlock/race if signaling assumptions break; TODOs note missing timeout and limited compatibility with concat/hls.
- **Study notes:** Track state transitions for seek (`seek_request`/`seek_completed`) and EOF/error propagation from inner read to main thread.

### `sources/multimedia/ffmpeg/libavformat/au.c`
- **Purpose:** AU demuxer and muxer in one unit (`ff_au_demuxer`, `ff_au_muxer`), including annotation metadata parsing/writing.
- **Important symbols/config:** `codec_au_tags`; `AU_UNKNOWN_SIZE`; annotation key mapping; mux header size alignment to 8 bytes.
- **Dependencies:** PCM helpers (`ff_pcm_read_packet/seek`), raw encoder helper (`ff_raw_write_packet`), `AVBPrint`, codec tag API.
- **Integration role:** Reads/writes Sun AU headers, codec/sample format metadata, annotations, and patches final data size on seekable outputs.
- **Risks:** ADPCM G726 tag variants have special bit-depth/block-align mapping; malformed annotation parsing may truncate metadata; mux trailer size patch skipped for large/non-seekable outputs.
- **Study notes:** Check case-sensitivity mismatch between mux keys (`Title`) and demux normalized keys (`title`) for metadata round-trip expectations.

### `sources/multimedia/ffmpeg/libavformat/av1.c`
- **Purpose:** Shared AV1 helper routines for muxers: OBU filtering, AV1 sequence header parsing, and av1C writing.
- **Important symbols/config:** `AV1SequenceParameters`; `ff_av1_filter_obus`, `ff_av1_filter_obus_buf`; `ff_av1_parse_seq_header`; `ff_isom_write_av1c`.
- **Dependencies:** AV1 parser (`parse_obu_header`, `get_obu_bit_length`), bitstream get/put bits, AVIO dyn buffers.
- **Integration role:** Normalizes AV1 bitstreams for container needs (drop non-sample OBUs), extracts sequence config, and generates ISOBMFF AV1CodecConfigurationRecord.
- **Risks:** Bitstream parsing is spec-sensitive; malformed OBU lengths/types can fail late; mixed prebuilt av1C vs raw OBU handling must detect correctly.
- **Study notes:** Distinguish two input modes in `ff_isom_write_av1c` (already av1C vs raw OBUs) and offset optimization behavior in `ff_av1_filter_obus_buf`.

### `sources/multimedia/ffmpeg/libavformat/av1.h`
- **Purpose:** Header defining AV1 mux-helper API and sequence-parameter struct.
- **Important symbols/config:** `AV1SequenceParameters` fields for profile/level/bitdepth/chroma/color metadata; function prototypes for filtering/parsing/av1C.
- **Dependencies:** `avio.h`, stdint.
- **Integration role:** Common interface consumed by container muxers needing AV1 extradata/sample sanitization.
- **Risks:** Struct/API changes ripple across muxers.
- **Study notes:** Useful as contract when tracing AV1-in-MP4/Matroska codepaths that call these helpers.

### `sources/multimedia/ffmpeg/libavformat/av1dec.c`
- **Purpose:** AV1 raw bitstream demuxers for Annex B (`ff_av1_demuxer`) and low-overhead OBU (`ff_obu_demuxer`).
- **Important symbols/config:** `AV1DemuxContext` with `AVBSFContext *bsf`; AVOption `framerate`; LEB128 parser `leb`; OBU readers/probers; mandatory `av1_frame_merge` BSF pipeline.
- **Dependencies:** AV1 parse helpers, BSF subsystem, FFmpeg demux framework.
- **Integration role:** Reads raw OBU units, validates unit framing (temporal/frame/obu sizes), then merges frame OBUs via BSF before emitting packets.
- **Risks:** Size-accounting errors can produce invalid-data exits; requires `av1_frame_merge` availability; differing seek semantics between Annex B and low-overhead OBU modes.
- **Study notes:** Follow packet path: input unit read -> BSF send/receive loop; probe logic strongly depends on first Temporal Delimiter OBU conventions.

### `sources/multimedia/ffmpeg/libavformat/avc.c`
- **Purpose:** Shared H.264/AVC helper functions for muxers: AVCC writing, AnnexB extradata conversion, SPS parsing.
- **Important symbols/config:** `ff_isom_write_avcc`, `ff_avc_write_annexb_extradata`, `ff_avc_decode_sps`; internal Golomb readers and SAR table.
- **Dependencies:** NAL unit parser (`ff_nal_parse_units_buf`, RBSP extraction), H.264 constants, bitstream readers.
- **Integration role:** Converts raw Annex-B parameter sets into ISO `avcC`, extracts SPS properties (profile, bit depth, chroma format, SAR) for container metadata and compatibility boxes.
- **Risks:** Strict assumptions about SPS/PPS presence/order; malformed NAL lengths can invalidate conversion; advanced-profile extension fields require careful SPS decode.
- **Study notes:** Compare passthrough path (already non-startcode, likely avcC) vs conversion path; verify failure modes when SPS/PPS counts exceed bounds.

### `sources/multimedia/ffmpeg/libavformat/avc.h`
- **Purpose:** Header exposing AVC helper APIs and minimal SPS struct (`H264SPS`).
- **Important symbols/config:** prototypes for AVCC/AnnexB helpers and SPS decoder; `H264SPS` fields including SAR.
- **Dependencies:** `rational.h`, `avio.h`.
- **Integration role:** Shared contract for muxers/container writers that need AVC extradata transforms.
- **Risks:** If struct fields diverge from parser expectations, downstream metadata writes break.
- **Study notes:** Use as reference for what SPS properties are intentionally surfaced to mux side.

### `sources/multimedia/ffmpeg/libavformat/avformat.c`
- **Purpose:** Core libavformat utility implementation: lifecycle cleanup, stream/program/group management, stream matching, timing helpers, and URL/IO helpers.
- **Important symbols/config:** `avformat_free_context`, `ff_free_stream`, `ff_flush_packet_queue`, `av_find_best_stream`, `avformat_match_stream_specifier`, `avpriv_set_pts_info`, `ff_format_check_set_url`, `ff_format_io_close`.
- **Dependencies:** Broad cross-lib dependencies (avcodec, bsf, IAMF, URL parsing, dict/packet utilities, internal format context structs).
- **Integration role:** Foundational infrastructure used by nearly all demuxers/muxers for object ownership, metadata/program bookkeeping, stream selection, and protocol safety checks.
- **Risks:** High blast radius: memory ownership mistakes or stream-specifier parsing bugs affect many formats; legacy timing compatibility blocks (`FF_API_INTERNAL_TIMING`) are subtle.
- **Study notes:** For architecture study, segment by concern: teardown/ownership, program APIs, stream selection heuristics, stream-specifier grammar, and URL whitelist/blacklist enforcement.

