# Research: sources/multimedia/ffmpeg/libavformat/jpegxl_anim_dec.c

Source group: `group-023558-aeb367e10c6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/img2dec.c`
- **Purpose:** Core `image2`/`image2pipe` demux logic; reads single images, numbered sequences, globbed sets, or piped image data as packets.
- **Important symbols/config:** `ff_img_read_header`, `ff_img_read_packet`, `img_read_seek`, `find_image_range`, `infer_size`; options `pattern_type`, `start_number`, `start_number_range`, `ts_from_file`, `export_path_metadata`, `framerate`, `pixel_format`, `video_size`, `loop`, `frame_size`.
- **Dependencies:** `AVIO`, `AVBPrint`, `ff_bprint_get_frame_filename`, `ff_guess_image2_codec`, `ffstream(...)->need_parsing`, optional `glob()`, many per-format probe helpers.
- **Integration role:** Shared backend for `ff_image2_demuxer`, `ff_image2pipe_demuxer`, plus many auto-generated `*_pipe` demuxers via `IMAGEAUTO_DEMUXER`.
- **Risks:** Filename/pattern behavior is subtle (`PT_NONE` fallback, glob availability); metadata export only when explicitly enabled; `ts_from_file` incompatible with pipes; split-plane path rewriting is extension-dependent.
- **Study notes:** Probe scoring and format sniffing balance extension and magic; packet side-data embeds source path/basename for filters like `drawtext`.

### `sources/multimedia/ffmpeg/libavformat/img2enc.c`
- **Purpose:** `image2`/`image2pipe` muxing for writing image sequences, single-updated files, strftime/PTS-based filenames, and split-plane raw output.
- **Important symbols/config:** `VideoMuxData`, `write_packet`, `write_packet_pipe`, `write_muxed_file`; options `update`, `start_number`, `strftime`, `frame_pts`, `atomic_writing`, `protocol_opts`.
- **Dependencies:** `ff_bprint_get_frame_filename`, `ff_format_io_close`, `ff_rename`, nested muxing via `avformat_alloc_output_context2`.
- **Integration role:** Registers `ff_image2_muxer` and `ff_image2pipe_muxer`; can wrap packets through specific image muxers (`gif`, `fits`, `avif`) when needed.
- **Risks:** Missing `%d` pattern blocks multi-frame output unless `update`; atomic temp+rename may fail on some targets/protocols; split-plane sizing assumes consistent planar layout/depth.
- **Study notes:** `query_codec` is permissive below normal compliance; extension `.y` auto-enables planar split behavior.

### `sources/multimedia/ffmpeg/libavformat/imx.c`
- **Purpose:** Demuxer for Simbiosis Interactive `.imx` (video + mono PCM) chunked format.
- **Important symbols/config:** `SimbiosisIMXDemuxContext`, `simbiosis_imx_probe`, `simbiosis_imx_read_header`, `simbiosis_imx_read_packet`; chunk types `0xAA97/98/99/FF`.
- **Dependencies:** palette side-data (`AV_PKT_DATA_PALETTE`), `AV_CODEC_ID_SIMBIOSIS_IMX`, `AV_CODEC_ID_PCM_U8`.
- **Integration role:** Exposes `ff_simbiosis_imx_demuxer` with two streams and chunk-driven packetization.
- **Risks:** Strict chunk validation; unexpected chunk types hard-fail; palette update ordering affects keyframe marking.
- **Study notes:** First video packet position tracking is used to mark early palette-bearing video packets as keyframes.

### `sources/multimedia/ffmpeg/libavformat/ingenientdec.c`
- **Purpose:** Demux raw Ingenient MJPEG frames (`MJPG`-framed payloads).
- **Important symbols/config:** `ingenient_probe`, `ingenient_read_packet`, `ff_ingenient_demuxer`.
- **Dependencies:** raw video helper header (`ff_raw_video_read_header`), codec fixed to `AV_CODEC_ID_MJPEG`.
- **Integration role:** Minimal container splitter for legacy `.cgi` streams.
- **Risks:** Header fields `unk1/unk2` unused; no robust recovery if frame marker is broken.
- **Study notes:** Probe requires `MJPG` tag + embedded JPEG SOI at offset 48.

### `sources/multimedia/ffmpeg/libavformat/internal.h`
- **Purpose:** Central internal libavformat API/types used across demuxers/muxers.
- **Important symbols/config:** `FFFormatContext`, `FFStream`, `ffformatcontext()`, `ffstream()`, `PROBE_BUF_MIN/MAX`, `AVCodecTag`, many helper prototypes (`ff_bprint_get_frame_filename`, `ff_format_io_close`, `ff_guess_image2_codec`, etc.).
- **Dependencies:** core FFmpeg public structs + packet internals.
- **Integration role:** Contract layer between generic format core and per-format modules.
- **Risks:** ABI/layout assumptions are critical; many demuxers cast public structs to internal wrappers.
- **Study notes:** `FFStream` carries parser/probe/index/timestamp state that often explains per-demuxer behavior.

### `sources/multimedia/ffmpeg/libavformat/ip.c`
- **Purpose:** Shared IP address/source-filter utilities for network protocols.
- **Important symbols/config:** `ff_ip_check_source_lists`, `ff_ip_resolve_host`, `ff_ip_parse_sources`, `ff_ip_parse_blocks`, `ff_ip_reset_filters`.
- **Dependencies:** `getaddrinfo`, `sockaddr_storage`, `av_dynarray2_add`, `av_get_token`.
- **Integration role:** Used by UDP-like protocols to enforce include/exclude source lists.
- **Risks:** Include and exclude lists cannot coexist; parse aborts on first bad hostname.
- **Study notes:** Return convention: `ff_ip_check_source_lists` returns `1` when packet should be dropped.

### `sources/multimedia/ffmpeg/libavformat/ip.h`
- **Purpose:** Public internal header for IP filter structures/APIs.
- **Important symbols/config:** `IPSourceFilters` fields for include/exclude arrays and counts.
- **Dependencies:** `network.h` socket types.
- **Integration role:** Shared declaration point for transport/protocol modules.
- **Risks:** Callers must free/reset via `ff_ip_reset_filters`.
- **Study notes:** API semantics are drop/allow oriented, not boolean “matched”.

### `sources/multimedia/ffmpeg/libavformat/ipfsgateway.c`
- **Purpose:** `ipfs:`/`ipns:` protocol bridge that rewrites to HTTP gateway URLs.
- **Important symbols/config:** `IPFSGatewayContext`, `translate_ipfs_to_http`, `populate_ipfs_gateway`; option `gateway`.
- **Dependencies:** env vars (`IPFS_GATEWAY`, `IPFS_PATH`, `HOME`), local gateway file lookup, inner URL protocol via `ffurl_open_whitelist`.
- **Integration role:** Registers `ff_ipfs_gateway_protocol` and `ff_ipns_gateway_protocol`.
- **Risks:** Startup relies on environment/file conventions; path-length guards are strict; no direct gateway health check before open.
- **Study notes:** Explicitly encourages local gateway use; validates gateway scheme must be `http://` or `https://`.

### `sources/multimedia/ffmpeg/libavformat/ipmovie.c`
- **Purpose:** Interplay MVE demuxer handling chunk/opcode-driven interleaved audio/video.
- **Important symbols/config:** `IPMVEContext`, `process_ipmovie_chunk`, `load_ipmovie_packet`, opcode constants (`OPCODE_*`), chunk constants (`CHUNK_*`).
- **Dependencies:** custom packet assembly (video data + decode map + skip map), palette side-data, param-change side-data.
- **Integration role:** `ff_ipmovie_demuxer` for classic game video assets.
- **Risks:** Complex state machine; many strict opcode version/size checks; malformed chunks quickly become `AVERROR_INVALIDDATA`.
- **Study notes:** Audio stream may be initialized lazily after first relevant opcodes; `frame_pts_inc` derives from timer opcode.

### `sources/multimedia/ffmpeg/libavformat/ipudec.c`
- **Purpose:** Raw IPU video demuxer.
- **Important symbols/config:** `ipu_read_probe`, `ipu_read_header`, `ff_ipu_demuxer`.
- **Dependencies:** raw packet reader `ff_raw_read_partial_packet`, parsing flag `AVSTREAM_PARSE_FULL_RAW`.
- **Integration role:** Lightweight wrapper mapping header fields to `AV_CODEC_ID_IPU`.
- **Risks:** Minimal validation beyond nonzero critical fields.
- **Study notes:** Duration and frame count both come from same header field.

### `sources/multimedia/ffmpeg/libavformat/ircam.c`
- **Purpose:** IRCAM codec-tag lookup tables (LE/BE variants).
- **Important symbols/config:** `ff_codec_ircam_le_tags`, `ff_codec_ircam_be_tags`.
- **Dependencies:** `AVCodecTag` mapping infra.
- **Integration role:** Shared by IRCAM demuxer and muxer.
- **Risks:** Table mismatch would break codec detection/writing interoperability.
- **Study notes:** Only PCM/A-law/µ-law/floating-point PCM tags are mapped.

### `sources/multimedia/ffmpeg/libavformat/ircam.h`
- **Purpose:** Declarations for IRCAM tag tables.
- **Important symbols/config:** externs for `ff_codec_ircam_be_tags` / `ff_codec_ircam_le_tags`.
- **Dependencies:** `internal.h`.
- **Integration role:** Bridge header for `ircamdec.c` and `ircamenc.c`.
- **Risks:** None beyond normal declaration consistency.
- **Study notes:** Small but required for shared mapping reuse.

### `sources/multimedia/ffmpeg/libavformat/ircamdec.c`
- **Purpose:** Berkeley/IRCAM/CARL sound format demuxer.
- **Important symbols/config:** `ircam_probe`, endianness `table[]`, `ircam_read_header`, `ff_ircam_demuxer`.
- **Dependencies:** float-int conversion (`av_int2float`), codec-tag lookup, PCM packet/seek helpers.
- **Integration role:** Parses IRCAM header, selects codec by tag, then defers packet IO to generic PCM.
- **Risks:** Unknown tag or insane channels/sample rate fails hard; fixed 1008-byte skip assumes standard header extension area.
- **Study notes:** Endianness determined by magic variants, not host.

### `sources/multimedia/ffmpeg/libavformat/ircamenc.c`
- **Purpose:** IRCAM muxer writing little-endian IRCAM headers plus raw PCM payload.
- **Important symbols/config:** `ircam_write_header`, `ff_ircam_muxer`.
- **Dependencies:** tag lookup against LE table, `ff_raw_write_packet`.
- **Integration role:** Counterpart to demuxer for `.sf/.ircam` output.
- **Risks:** Unsupported codec rejected; writes LE magic/tag format only.
- **Study notes:** Data size is implicit via file length; header pad is zero-filled 1008 bytes.

### `sources/multimedia/ffmpeg/libavformat/isom.c`
- **Purpose:** Common ISO BMFF/MOV utilities: object-type maps, language mapping, descriptor parsing, channel layout writing, track-kind mapping.
- **Important symbols/config:** `ff_mp4_obj_type`, `ff_mov_iso639_to_lang`, `ff_mov_lang_to_iso639`, `ff_mp4_read_descr*`, `ff_mp4_read_dec_config_descr`, `ff_mov_write_chan`.
- **Dependencies:** MPEG-4 audio parser, channel layout APIs, codec/tag mapping.
- **Integration role:** Shared implementation used by MOV/MP4 demuxers/muxers.
- **Risks:** Descriptor parsing must bound lengths; language conversion has dual legacy/new semantics; channel layout fallback may lose semantic richness.
- **Study notes:** AAC config parsing can override stream channels/sample-rate from AudioSpecificConfig.

### `sources/multimedia/ffmpeg/libavformat/isom.h`
- **Purpose:** Major shared MOV/MP4 internal type/flag definitions.
- **Important symbols/config:** `MOVContext`, `MOVStreamContext`, fragment/index structs, atom/sample table structs, flags (`MOV_TFHD_*`, `MOV_TRUN_*`, etc.), helper APIs.
- **Dependencies:** encryption/stereo/spherical/mastering metadata structs, `internal.h`.
- **Integration role:** Core data model for MOV/MP4 parsing/writing across multiple source files.
- **Risks:** Very stateful and large; incorrect initialization/ownership can cause subtle demux/mux bugs.
- **Study notes:** Contains both classic atom-table and fragmented-MP4 tracking paths, plus HEIF item support.

### `sources/multimedia/ffmpeg/libavformat/isom_tags.c`
- **Purpose:** MOV/MP4 codec fourcc/tag mapping tables for video/audio.
- **Important symbols/config:** `ff_codec_movvideo_tags`, `ff_codec_movaudio_tags`, accessor funcs `avformat_get_mov_video_tags`, `avformat_get_mov_audio_tags`.
- **Dependencies:** `AVCodecTag` mapping system.
- **Integration role:** Central registry used by MOV/MP4 mux/demux for codec identification.
- **Risks:** Duplicate/legacy tags can be ambiguous; table order influences preferred mappings.
- **Study notes:** Includes broad legacy ecosystem coverage (QuickTime, AVID, XDCAM, Dolby Vision, etc.).

### `sources/multimedia/ffmpeg/libavformat/iss.c`
- **Purpose:** Funcom ISS ADPCM demuxer parsing a tokenized textual header then fixed-size audio packets.
- **Important symbols/config:** `IssDemuxContext`, `get_token`, `iss_read_header`, `iss_read_packet`.
- **Dependencies:** `AV_CODEC_ID_ADPCM_IMA_ISS`, channel layout helpers.
- **Integration role:** Converts header metadata into stream params and emits block packets.
- **Risks:** Token parsing is fragile to malformed spacing/termination; packet reads demand exact configured size.
- **Study notes:** PTS is derived from byte position and channels, not explicit timestamps.

### `sources/multimedia/ffmpeg/libavformat/iv8.c`
- **Purpose:** IndigoVision 8000 video demuxer reassembling frames from multiple transport packets.
- **Important symbols/config:** `probe`, `read_packet`, packet header fields (`type`, `size`, `flags`, `pts`).
- **Dependencies:** MPEG-4 parser (`AV_CODEC_ID_MPEG4`, full parsing).
- **Integration role:** Concatenates payload segments until `flags & 0x80` marks frame completion.
- **Risks:** Probe is heuristic and weak; negative/short sizes return generic errors; type `258` packets are skipped control/padding.
- **Study notes:** First packet sets PTS and position baseline; later packets append via `av_append_packet`.

### `sources/multimedia/ffmpeg/libavformat/ivfdec.c`
- **Purpose:** IVF demuxer for VP8/VP9/other fourcc-tagged raw video frames.
- **Important symbols/config:** `read_header`, DKIF validation, `time_base`, per-frame `{size, pts}` packet read.
- **Dependencies:** tag lookup via `ff_codec_bmp_tags`, parser need `AVSTREAM_PARSE_HEADERS`.
- **Integration role:** Simple container splitter for On2 IVF test/transport files.
- **Risks:** Trusts frame size field directly; malformed time base rejected.
- **Study notes:** Sets `st->duration = st->nb_frames` for historical compatibility.

### `sources/multimedia/ffmpeg/libavformat/ivfenc.c`
- **Purpose:** IVF muxer for VP8/VP9/AV1 streams.
- **Important symbols/config:** `IVFEncContext`, `ivf_init`, `ivf_write_header`, `ivf_write_packet`, `ivf_write_trailer`.
- **Dependencies:** bitstream filters `vp9_superframe` and `av1_metadata td=insert`.
- **Integration role:** Writes DKIF header + per-frame `{size, pts}` records; backpatches frame count for seekable outputs.
- **Risks:** Non-seekable outputs keep placeholder frame count; only VP8/VP9/AV1 accepted.
- **Study notes:** `last_pts/last_pkt_duration` tracked but only frame count is currently patched.

### `sources/multimedia/ffmpeg/libavformat/jacosubdec.c`
- **Purpose:** JACOsub subtitle demuxer with directive parsing and two-pass timestamp handling.
- **Important symbols/config:** `JACOsubContext`, `timed_line`, `read_ts`, `get_shift`, `jacosub_read_header`.
- **Dependencies:** subtitles queue helpers (`ff_subtitles_queue_*`), JACOsub helpers from `libavcodec/jacosub.h`.
- **Integration role:** Collects lines, parses script-wide directives (`SHIFT`, `TIMERES`), emits subtitle packets with PTS/duration.
- **Risks:** Command parsing is permissive/legacy; malformed shifts/timeres may silently fallback.
- **Study notes:** `SHIFT`/`TIMERES` affect whole script, so timing is finalized after full read.

### `sources/multimedia/ffmpeg/libavformat/jacosubenc.c`
- **Purpose:** JACOsub muxer that writes extradata directives then raw subtitle packets.
- **Important symbols/config:** `jacosub_write_header`, `ff_jacosub_muxer`.
- **Dependencies:** generic raw packet writer `ff_raw_write_packet`.
- **Integration role:** Simple serializer counterpart to demuxer.
- **Risks:** No validation of subtitle line syntax on output.
- **Study notes:** Preserves directive block via codec `extradata` if present.

### `sources/multimedia/ffmpeg/libavformat/jpegtables.c`
- **Purpose:** Build/link shim for JPEG table symbols.
- **Important symbols/config:** includes `libavcodec/jpegtabs.h` only.
- **Dependencies:** libavcodec JPEG tables.
- **Integration role:** Ensures format-layer objects can reference shared MJPEG tables.
- **Risks:** None in-file; purely a compilation unit anchor.
- **Study notes:** No runtime logic.

### `sources/multimedia/ffmpeg/libavformat/jpegxl_anim_dec.c`
- **Purpose:** Demuxer for animated JPEG XL as a single-packet bitstream with proper timebase.
- **Important symbols/config:** `JXLAnimDemuxContext`, `jpegxl_anim_probe`, `jpegxl_anim_read_header`, `jpegxl_anim_read_packet`.
- **Dependencies:** JPEG XL parser helpers (`ff_jpegxl_parse_codestream_header`, `ff_jpegxl_collect_codestream_header`), codec `AV_CODEC_ID_JPEGXL_ANIM`.
- **Integration role:** Parses animation metadata and emits full file payload packet for downstream decoder/parser.
- **Risks:** Large-file memory use (single-packet read); assumes seekable size or fallback chunk size.
- **Study notes:** Supports raw codestream and ISOBMFF container signatures.

### `sources/multimedia/ffmpeg/libavformat/jpegxl_parse.c`
- **Purpose:** Thin wrapper exposing JPEG XL parser implementation inside libavformat build.
- **Important symbols/config:** direct include of `libavcodec/jpegxl_parse.c`.
- **Dependencies:** libavcodec parser source.
- **Integration role:** Reuses parser code without duplicate implementation.
- **Risks:** Tight coupling to codec parser internals/source layout.
- **Study notes:** Acts as a compilation bridge, not a distinct algorithm.

### `sources/multimedia/ffmpeg/libavformat/jvdec.c`
- **Purpose:** Demuxer for Bitmap Brothers JV files with alternating audio/video/padding parts per indexed frame.
- **Important symbols/config:** `JVDemuxContext`, `JVFrame`, `read_header`, `read_packet`, `read_seek`.
- **Dependencies:** internal index entries (`FFStream.index_entries`), palette-capable JV video codec.
- **Integration role:** Builds per-frame index from header table, then emits audio and video packets in state machine order.
- **Risks:** Corrupt frame size math can desync; some invalid entries are tolerated unless `AV_EF_EXPLODE`.
- **Study notes:** Video packet includes 5-byte JV preamble (size + type) before payload/palette bytes.

### `sources/multimedia/ffmpeg/libavformat/kvag.c`
- **Purpose:** Demuxer/muxer for Simon & Schuster Interactive KVAG ADPCM format.
- **Important symbols/config:** `KVAGHeader`, `kvag_read_header/packet/seek`, `kvag_write_header/trailer`; constants `KVAG_TAG`, `KVAG_HEADER_SIZE`.
- **Dependencies:** codec `AV_CODEC_ID_ADPCM_IMA_SSI`, raw write helper.
- **Integration role:** Symmetric IO for `.vag` with fixed 14-byte header and ADPCM payload.
- **Risks:** Muxing requires seekable output for backpatching data size; >2 channels rejected; oversized final files warn and become invalid.
- **Study notes:** Demux duration derives from `data_size` and ADPCM nibble math.

### `sources/multimedia/ffmpeg/libavformat/lafdec.c`
- **Purpose:** Demuxer for multi-stream “Limitless Audio Format” with per-second interleaved channel-presence bitmaps.
- **Important symbols/config:** `LAFContext`, `StreamParams`, `laf_read_header`, `laf_read_packet`; `MAX_STREAMS=4096`.
- **Dependencies:** custom buffer deinterleaving, PCM codec selection by quality level.
- **Integration role:** Expands one container into many mono streams with positional metadata-derived layouts.
- **Risks:** Very high stream-count/resource pressure; strict bounds checks; header bitmap/data consistency required.
- **Study notes:** Reads a stored-stream bitmap, then deinterleaves each active stream’s one-second audio block.

### `sources/multimedia/ffmpeg/libavformat/latmenc.c`
- **Purpose:** LOAS/LATM audio muxer for AAC/ALS (and passthrough AAC_LATM).
- **Important symbols/config:** `LATMContext`, option `smc-interval`, `latm_decode_extradata`, `latm_write_frame_header`, `latm_write_packet`.
- **Dependencies:** MPEG-4 Audio config parser, optional bitstream filter insertion (`aac_adtstoasc`), bit-level writer APIs.
- **Integration role:** Produces LATM AudioMuxElements wrapped in LOAS sync headers for transport-style AAC/ALS streams.
- **Risks:** Hard packet size cap (`0x1fff`); unsupported AOTs rejected; requires valid extradata or recoverable side-data.
- **Study notes:** Periodically re-emits StreamMuxConfig based on `smc-interval`; includes special handling for byte-aligned DSE bits.

