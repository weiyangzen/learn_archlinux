# Research: sources/multimedia/ffmpeg/libavformat/mpeg4audio_sample_rates.c

Source group: `group-023562-addcd72c4e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/mmsh.c`
- **Purpose:** Implements MMS-over-HTTP (`mmsh`) URLProtocol: handshake, ASF header retrieval, stream data chunk parsing, read/seek/close.
- **Important symbols/config:** `MMSHContext`, `ChunkType`, `get_chunk_header()`, `get_http_header_data()`, `mmsh_open_internal()`, `mmsh_read_seek()`, `USERAGENT`, `CLIENTGUID`.
- **Dependencies:** Shared MMS helpers (`mms.h`: `ff_mms_asf_header_parser`, `ff_mms_read_header`, `ff_mms_read_data`), URL/HTTP layer (`ffurl_*`, `av_opt_set`), AVIO/log/memory utils.
- **Integration role:** Network frontend for ASF packetized MMS streams in lavf; registers as `ff_mmsh_protocol` (`name="mmsh"`).
- **Risks:** Complex two-stage HTTP handshake; header-size reset logic looks fragile (`asf_header_size` reassignment/log order); seek reopens connection and swaps `priv_data`, so failure paths are sensitive.
- **Study notes:** Compare behavior with `mmst.c` for stream-change and packet padding semantics; verify `Pragma` header formatting around `stream-time`.

### `sources/multimedia/ffmpeg/libavformat/mmst.c`
- **Purpose:** Implements MMS-over-TCP (`mmst`) protocol with command/response handshake and ASF media/header packet handling.
- **Important symbols/config:** `MMSTContext`, client/server packet enums, `start_command_packet()`, `send_*` handshake functions, `get_tcp_server_response()`, `mms_safe_send_recv()`.
- **Dependencies:** MMS core (`mms.h`), URL/network I/O, bytestream helpers, ASF parser/read helpers.
- **Integration role:** Alternative MMS transport to `mmsh`; registered as `ff_mmst_protocol`.
- **Risks:** Hardcoded `LOCAL_ADDRESS`/`LOCAL_PORT`; protocol parser heavily stateful; mixed command/data parsing with many size checks—any malformed packet edge can desync.
- **Study notes:** Handshake order is explicit and useful for debugging server compatibility (`INITIAL -> TIMING -> PROTOCOL -> FILE -> HEADER -> STREAM_ID -> MEDIA`).

### `sources/multimedia/ffmpeg/libavformat/mods.c`
- **Purpose:** Demuxer for MobiClip MODS files.
- **Important symbols/config:** `MODSDemuxContext.index_pos`, `mods_probe()`, `mods_read_header()`, `mods_read_packet()`.
- **Dependencies:** AVIO demux primitives, index APIs (`av_add_index_entry`, `avformat_index_get_entry*`), codec ID `AV_CODEC_ID_MOBICLIP`.
- **Integration role:** Adds `.mods` input support via `ff_mods_demuxer`.
- **Risks:** Keyframe detection in `read_packet` appears to query index by timestamp using packet byte position (`pos`), which may be semantically mismatched.
- **Study notes:** Container assumptions are explicit: keyframe index is expected after packet area.

### `sources/multimedia/ffmpeg/libavformat/moflex.c`
- **Purpose:** Demuxer for MobiClip MOFLEX container with block-level bit-coded packet descriptors.
- **Important symbols/config:** `MOFLEXDemuxContext`, custom `BitReader` (`pop`, `pop_int`, `pop_length`), `moflex_read_sync()`, `moflex_read_packet()`.
- **Dependencies:** AVIO/bytestream APIs, AVPacket append/move helpers, dynamic stream creation.
- **Integration role:** Parses stream descriptors on sync blocks, accumulates fragmented per-stream data until end-of-frame, outputs keyed packets.
- **Risks:** Bitstream parsing is dense; bad bounds in variable-length parsing could corrupt state; per-stream `st->priv_data` packet ownership requires correct `read_close`.
- **Study notes:** `AVFMTCTX_NOHEADER` + seek reset (`in_block=0`) indicate progressive stream discovery/recovery design.

### `sources/multimedia/ffmpeg/libavformat/mov_chan.c`
- **Purpose:** Central MOV/MP4 channel-layout mapping logic (`chan`/`chnl` atoms), including Apple tags and ISO/IEC 23001-8 mapping.
- **Important symbols/config:** Large `MOV_CH_LAYOUT_MAP`, `iso_ch_layout_map`, `find_layout_map()`, `mov_get_channel_layout()`, `ff_mov_get_channel_layout_tag()`, `ff_mov_read_chan()`, `ff_mov_read_chnl()`.
- **Dependencies:** `libavutil/channel_layout`, codec IDs, MOV tag enums from `mov_chan.h`, AVIO.
- **Integration role:** Shared by MOV demux/mux code to translate between container tags/bitmaps/descriptions and `AVChannelLayout`.
- **Risks:** Many edge cases (omitted channels, unknown labels, strict-vs-warning behavior); correctness depends on exact map maintenance.
- **Study notes:** Static asserts enforce tag/channel-count consistency at compile time, which is a strong safety mechanism.

### `sources/multimedia/ffmpeg/libavformat/mov_chan.h`
- **Purpose:** Public interface and enum definitions for MOV channel layout tags and read/write helpers.
- **Important symbols/config:** `enum MovChannelLayoutTag`, prototypes for `ff_mov_get_channel_layout_tag`, `ff_mov_read_chan`, `ff_mov_get_channel_config_from_layout`, `ff_mov_get_channel_positions_from_layout`, `ff_mov_read_chnl`.
- **Dependencies:** AVCodecParameters, AVChannelLayout, AVFormat types.
- **Integration role:** Contract header for MOV mux/demux channel-layout handling.
- **Risks:** Enum/tag semantics include historical Apple ambiguities (documented in comments), so misuse across callers is possible.
- **Study notes:** Useful entry point before reading `mov_chan.c`.

### `sources/multimedia/ffmpeg/libavformat/mov_esds.c`
- **Purpose:** Reads `esds` atom descriptors and decoder config from MP4/MOV.
- **Important symbols/config:** `ff_mov_read_esds()`, descriptor tags (`MP4ESDescrTag`, `MP4DecConfigDescrTag`).
- **Dependencies:** `isom.h` MP4 descriptor parser helpers (`ff_mp4_read_descr`, `ff_mp4_parse_es_descr`, `ff_mp4_read_dec_config_descr`).
- **Integration role:** Small adapter hooking MP4 ES descriptor parsing into stream codec initialization.
- **Risks:** Assumes target stream is last-added stream; malformed descriptor order can reduce parsed metadata.
- **Study notes:** Minimal wrapper; core behavior is in shared MP4 descriptor utilities.

### `sources/multimedia/ffmpeg/libavformat/movenc.h`
- **Purpose:** Core internal declarations for MOV/MP4 muxer state, track state, modes, flags, and helper APIs.
- **Important symbols/config:** `MOVTrack`, `MOVMuxContext`, `MOVIentry`, mode flags (`MODE_MP4`, etc.), mux flags (`FF_MOV_FLAG_*`), `ff_mov_write_packet()`.
- **Dependencies:** `avformat.h`, packet internals, CENC context header (`movenccenc.h`).
- **Integration role:** Structural backbone used across movenc implementation files (fragmentation, hinting, encryption, TTML, IAMF, AVIF).
- **Risks:** Very large mutable state surface; incorrect flag combinations can affect mux conformance.
- **Study notes:** Read this before any `movenc_*.c` file to understand cross-module fields.

### `sources/multimedia/ffmpeg/libavformat/movenc_ttml.c`
- **Purpose:** Builds “squashed” TTML sample payloads for MOV/ISMV subtitle tracks, including fragment-aware time slicing.
- **Important symbols/config:** `ff_mov_generate_squashed_ttml_packet()`, `mov_write_ttml_document_from_queue()`, `empty_ttml_document`, `MOV_ISMV_TTML_TAG` behavior.
- **Dependencies:** Packet list helpers, dynamic AVIO buffers, child `ttml` muxer context.
- **Integration role:** Converts queued subtitle packets into one TTML document packet per fragment/sample.
- **Risks:** Queue split/put-back logic on fragment boundaries is intricate; timestamp clipping can drop “late” subtitles intentionally.
- **Study notes:** Fragment sync derives subtitle window from non-squashed tracks (`mov_calculate_start_and_end_of_other_tracks`).

### `sources/multimedia/ffmpeg/libavformat/movenc_ttml.h`
- **Purpose:** Declares TTML squashing helper for movenc.
- **Important symbols/config:** `ff_mov_generate_squashed_ttml_packet()`.
- **Dependencies:** `movenc.h`, AVFormat types.
- **Integration role:** Thin interface between main MOV muxer and TTML helper module.
- **Risks:** None in header itself; behavior depends entirely on queue/state correctness in caller.
- **Study notes:** Single-function API; easy to trace call sites.

### `sources/multimedia/ffmpeg/libavformat/movenccenc.c`
- **Purpose:** Implements MOV Common Encryption (CENC) writing: packet encryption, subsample tables, and related MP4 atoms (`senc/saio/saiz/sinf`).
- **Important symbols/config:** `ff_mov_cenc_write_packet`, `ff_mov_cenc_avc_*`, `ff_mov_cenc_av1_write_obus`, `ff_mov_cenc_write_stbl_atoms`, `ff_mov_cenc_init/free`.
- **Dependencies:** AES-CTR (`libavutil/aes_ctr`), CBS AV1 parser, NAL utilities, AVIO atom writing.
- **Integration role:** Encryption backend used by MOV muxer tracks when `cenc` is enabled.
- **Risks:** Subsample bookkeeping must stay exact; AV1 tile encryption path is complex and format-sensitive; allocation growth and per-packet state resets are critical.
- **Study notes:** Clear/encrypted split rules differ by codec path (full packet vs NAL body vs AV1 tile blocks).

### `sources/multimedia/ffmpeg/libavformat/movenccenc.h`
- **Purpose:** Declares CENC context and APIs for MOV muxer encryption.
- **Important symbols/config:** `MOVMuxCencContext`, `MOVMuxCencAV1TGInfo`, init/write/flush/free and atom-writing functions.
- **Dependencies:** AES-CTR, CBS, AVFormat/AVIO.
- **Integration role:** Shared contract used by `movenc` core and `movenccenc.c`.
- **Risks:** Context fields are stateful across packets/fragments; caller must obey lifecycle (`init -> write -> flush/free`).
- **Study notes:** Good checklist for encryption feature coverage (generic, AVC, AV1, atom emission).

### `sources/multimedia/ffmpeg/libavformat/movenchint.c`
- **Purpose:** RTP hint track generation for MOV/MP4 muxing.
- **Important symbols/config:** `ff_mov_init_hinting`, `ff_mov_add_hinted_packet`, `ff_mov_close_hinting`, sample-queue matching (`find_sample_match`, `describe_payload`).
- **Dependencies:** RTP chain muxer, AVIO dynamic buffers, MOV mux write path.
- **Integration role:** Creates hint track packets describing RTP payload construction from source media samples.
- **Risks:** Matching heuristics are approximate; queue memory ownership (`own_data`) and retention are easy to misuse.
- **Study notes:** Constructor strategy mixes immediate bytes and sample references for compact hint payloads.

### `sources/multimedia/ffmpeg/libavformat/mp3dec.c`
- **Purpose:** MP3 demuxer with robust probing, VBR tag parsing (Xing/Info/VBRI), replaygain/export, junk-skip, and seeking.
- **Important symbols/config:** `MP3DecContext`, `mp3_read_probe`, `mp3_parse_vbr_tags`, `mp3_seek`, `mp3_sync`, option `usetoc`.
- **Dependencies:** MPEG audio header parsing, ID3v1/v2, replaygain helpers, AVIO seek/index APIs.
- **Integration role:** Standard raw MP3 input with metadata and duration/seeking enhancements.
- **Risks:** Seek precision varies (TOC/scaled seek warning paths); malformed VBR headers may force bitrate-based duration.
- **Study notes:** Good example of layered seek strategy: TOC -> scaled estimate -> sync scan fallback.

### `sources/multimedia/ffmpeg/libavformat/mp3enc.c`
- **Purpose:** MP3 muxer with ID3v2/APIC, optional ID3v1, and Xing/LAME frame generation/update.
- **Important symbols/config:** `MP3Context`, `mp3_write_xing`, `mp3_xing_add_frame`, `mp3_update_xing`, options `id3v2_version`, `write_id3v1`, `write_xing`.
- **Dependencies:** ID3v1/v2 writers, MPEG audio tables/header parser, CRC/replaygain helpers, packet list queue.
- **Integration role:** Encodes MP3 elementary stream output plus metadata and seek/duration side information.
- **Risks:** Requires exactly one MP3 audio stream; attached-picture handling buffers audio until APIC complete; invalid audio frames are still written with warning.
- **Study notes:** Xing frame is written early and patched in trailer with final counters/TOC/CRC.

### `sources/multimedia/ffmpeg/libavformat/mpc.c`
- **Purpose:** Musepack SV7 demuxer with frame-level indexing and timestamp==frame-number logic.
- **Important symbols/config:** `MPCContext`, `MPCFrame`, `mpc_read_packet`, `mpc_read_seek`, constants `MPC_FRAMESIZE`, `DELAY_FRAMES`.
- **Dependencies:** AVIO bit-level reads, APE/id3 metadata parsing, index APIs.
- **Integration role:** Legacy Musepack container support (`ff_mpc_demuxer`).
- **Risks:** Partial on-the-fly seek table construction; bit alignment bookkeeping (`curbits`) can desync on corruption.
- **Study notes:** Seeks use known index or progressive packet stepping from last known frame.

### `sources/multimedia/ffmpeg/libavformat/mpc8.c`
- **Purpose:** Musepack SV8 demuxer with chunk parsing and optional compressed seektable decoding.
- **Important symbols/config:** `MPCContext`, `mpc8_get_chunk_header`, `mpc8_parse_seektable`, `mpc8_read_packet`.
- **Dependencies:** varlen utilities (`ffio_read_varlen`), bitreader/unary decoding, APE tag parser, index APIs.
- **Integration role:** Modern Musepack container demuxing (`ff_mpc8_demuxer`).
- **Risks:** Variable-length and delta-coded seek table parsing is sensitive to malformed data; chunk size overflow protections are essential.
- **Study notes:** Uses separate metadata chunks (`SO`, `ST`, `RG`, etc.) and avoids returning packets from APE tag area.

### `sources/multimedia/ffmpeg/libavformat/mpeg.c`
- **Purpose:** MPEG-PS demuxer (plus optional VobSub IDX demuxer under config) handling PES parsing, stream detection, indexing, and timestamp extraction.
- **Important symbols/config:** `MpegDemuxContext`, `mpegps_probe`, `mpegps_read_pes_header`, `mpegps_read_packet`, `mpegps_read_dts`; VobSub path (`ff_vobsub_demuxer`) includes subtitle queue parsing.
- **Dependencies:** MPEG constants/helpers from `mpeg.h`, AVIO/demux internals, subtitle queue APIs (when enabled).
- **Integration role:** Core program-stream demux in lavf; dynamically maps stream IDs/types including private stream codecs.
- **Risks:** Heuristic-heavy codec detection for private streams; PES parsing has many legacy branches (DVD/Sofdec/CCTV variants), increasing edge-case complexity.
- **Study notes:** `mpegps_read_pes_header` is the key routine; understand it before debugging packetization issues.

### `sources/multimedia/ffmpeg/libavformat/mpeg.h`
- **Purpose:** Shared MPEG constants and tiny helper for mux/demux (`ff_parse_pes_pts`).
- **Important symbols/config:** start codes, stream IDs/types (`STREAM_TYPE_*`), `lpcm_freq_tab`, `ff_parse_pes_pts`.
- **Dependencies:** `intreadwrite` macros.
- **Integration role:** Central protocol constants used across MPEG PS modules.
- **Risks:** None substantial; incorrect constant use in callers causes parser bugs.
- **Study notes:** Keep synchronized with systems-spec usage in parser code.

### `sources/multimedia/ffmpeg/libavformat/mpeg4audio_sample_rates.c`
- **Purpose:** Bridge translation unit that pulls MPEG-4 audio sample rate tables from libavcodec for lavf linkage.
- **Important symbols/config:** Only includes `libavcodec/mpeg4audio_sample_rates.h`.
- **Dependencies:** libavcodec table definitions.
- **Integration role:** Ensures table symbols are available where lavf expects them.
- **Risks:** Minimal; purely linkage/table exposure.
- **Study notes:** No runtime logic here.

### `sources/multimedia/ffmpeg/libavformat/mpegaudiotabs.c`
- **Purpose:** Bridge translation unit for MPEG audio common tables.
- **Important symbols/config:** Only includes `libavcodec/mpegaudiotabs.h`.
- **Dependencies:** libavcodec MPEG audio tables.
- **Integration role:** Same pattern as above: table symbol availability.
- **Risks:** Minimal.
- **Study notes:** No functional code path to audit.

