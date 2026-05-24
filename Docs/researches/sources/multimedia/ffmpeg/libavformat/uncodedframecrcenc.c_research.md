# Research: sources/multimedia/ffmpeg/libavformat/uncodedframecrcenc.c

Source group: `group-023576-9ab78d312d3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/tty.c`
- **Purpose:** Demuxes ANSI/ASCII “tele-typewriter” text files as pseudo-video (`AV_CODEC_ID_ANSI`), chunking characters into frame-like packets.
- **Key symbols/config:** `TtyDemuxContext` (`chars_per_frame`, `video_size`, `framerate`, `fsize`), `read_probe()` (ANSI-like heuristic + extension check), `efi_read()` and `ff_sauce_read()` metadata tail parsing.
- **Dependencies/integration:** Uses lavf demux hooks (`read_probe/read_header/read_packet`), AVOptions, SAUCE parser fallback to EFI trailer parsing.
- **Risks/study notes:** Probe is extension-biased and heuristic-heavy; PTS is derived from byte position (`pkt->pos / chars_per_frame`), and metadata-tail handling depends on seekability and footer correctness.

## `sources/multimedia/ffmpeg/libavformat/txd.c`
- **Purpose:** Demuxes RenderWare `.txd` texture dictionary chunks into TXD-coded video packets.
- **Key symbols/config:** Chunk IDs (`TXD_FILE/INFO/EXTRA/TEXTURE`), marker validation (`TXD_MARKER*`), `txd_read_packet()` chunk-walk with skip logic.
- **Dependencies/integration:** Creates one video stream (`AV_CODEC_ID_TXD`), leaves parameter extraction to decoder bitstream parsing.
- **Risks/study notes:** Strict marker/chunk-ID validation can reject variant files; unknown IDs are fatal; no timestamp model beyond fixed `time_base`.

## `sources/multimedia/ffmpeg/libavformat/ty.c`
- **Purpose:** Complex TiVo TY container demuxer for MPEG2 video + MPEG/AC3 audio across SA/DTiVo and Series1/Series2 variants.
- **Key symbols/config:** `TYDemuxContext`, chunk/record model (`CHUNK_SIZE`, `TyRecHdr`), detection pipeline (`analyze_chunk`), PES/PTS reconstruction (`check_sync_pes`, `demux_audio`, `demux_video`).
- **Dependencies/integration:** Uses internal MPEG constants (`VIDEO_ID`, `AUDIO_ID`), `ff_parse_pes_pts`, stream parsers (`AVSTREAM_PARSE_FULL_RAW`).
- **Risks/study notes:** Many format-specific heuristics/hacks (PTS adjustments, AC3 trimming, series/type inference); high regression risk around partial PES handling and chunk boundary conditions.

## `sources/multimedia/ffmpeg/libavformat/udp.c`
- **Purpose:** Implements `udp://` and `udplite://` URL protocols with multicast, source filters, buffering, and threaded RX/TX FIFOs.
- **Key symbols/config:** `UDPContext`, AVOptions (`buffer_size`, `ttl`, `reuse_socket`, `fifo_size`, `bitrate`, `sources`, `block`, `timeout`, etc.), threaded workers (`circular_buffer_task_rx/tx`).
- **Dependencies/integration:** Deeply tied to `network.h`, `ip.h`, URL protocol API (`URLProtocol`), pthread/cancel behavior, socket options across IPv4/IPv6.
- **Risks/study notes:** Platform divergence is significant (Windows vs POSIX cancellation/multicast behavior); buffer overrun and nonblocking semantics are subtle; option interactions (`bitrate` needs FIFO thread path) are easy to misconfigure.

## `sources/multimedia/ffmpeg/libavformat/uncodedframecrcenc.c`
- **Purpose:** Output muxer for testing: emits checksums/descriptors for uncoded audio/video `AVFrame`s.
- **Key symbols/config:** `write_uncoded_frame` path, per-type checksum functions (`video_frame_cksum`, `audio_frame_cksum`), sample-type-specific line checksum macros.
- **Dependencies/integration:** Uses `ff_framehash_write_header`, AVBPrint formatting, raw frame metadata from stream codecpar/frame fields.
- **Risks/study notes:** Audio checksum conversion for float/double is lossy/quantized by design; `write_packet` is unsupported (`ENOSYS`) so only uncoded-frame workflows apply.

## `sources/multimedia/ffmpeg/libavformat/unix.c`
- **Purpose:** `unix:` URL protocol over AF_UNIX sockets (stream/datagram/seqpacket), with optional listen mode.
- **Key symbols/config:** `UnixContext`, options (`listen`, `timeout`, `type`, `pkt_size`), `unix_open/read/write/close`.
- **Dependencies/integration:** Reuses lavf network helpers (`ff_listen_bind`, `ff_listen_connect`, `ff_network_wait_fd`), exports `URLProtocol`.
- **Risks/study notes:** Listener unlinks socket path on close/failure; wrong path lifecycle or concurrent listeners can race; datagram/seqpacket packet-size behavior depends on `pkt_size`.

## `sources/multimedia/ffmpeg/libavformat/url.c`
- **Purpose:** URL parsing/composition utilities and relative-to-absolute URL resolution for lavf internals.
- **Key symbols/config:** `ff_url_join`, `ff_url_decompose`, `ff_make_absolute_url2`, DOS-path handling, path simplification helpers.
- **Dependencies/integration:** Uses `URLComponents` contract from `url.h`; consumed broadly by protocol openers and path logic.
- **Risks/study notes:** Absolute URL logic intentionally differs for true URLs vs filesystem-like paths (symlink/`..` semantics); malformed IPv6 authority handling returns `EINVAL`.

## `sources/multimedia/ffmpeg/libavformat/url.h`
- **Purpose:** Private unbuffered I/O API contracts for protocol backends and core URLContext lifecycle.
- **Key symbols/config:** `URLContext`, `URLProtocol` callback table, open/read/write/seek/dir/delete/move APIs, whitelist/blacklist plumbing.
- **Dependencies/integration:** Central interface layer between `avio` and specific protocols (`udp`, `unix`, etc.).
- **Risks/study notes:** Callback semantics (nonblocking, EAGAIN/EINTR handling) are strict; protocol implementers must conform or break retry wrappers.

## `sources/multimedia/ffmpeg/libavformat/urldecode.c`
- **Purpose:** Percent-decoding utilities for query/key parsing.
- **Key symbols/config:** `urldecode()` core, public `ff_urldecode` and `ff_urldecode_len`, optional `+`→space behavior.
- **Dependencies/integration:** Used by option parsing (`ff_parse_opts_from_query_string`) and other URL parameter consumers.
- **Risks/study notes:** Invalid `%xx` sequences are preserved literally, not rejected; caller must size destination correctly (`ff_urldecode_len` guards this).

## `sources/multimedia/ffmpeg/libavformat/urldecode.h`
- **Purpose:** Declarations for URL decode helpers.
- **Key symbols/config:** API contracts for alloc-returning and bounded-buffer decode variants.
- **Dependencies/integration:** Shared by modules needing URL query decoding.
- **Risks/study notes:** `dest_len` contract is strict; misuse yields `AVERROR(EINVAL)`.

## `sources/multimedia/ffmpeg/libavformat/usmdec.c`
- **Purpose:** Demuxes CRI USM, dynamically discovering channels/streams from UTF metadata chunks while scanning packet chunks.
- **Key symbols/config:** `USMDemuxContext`, `USMChannel`, `parse_utf()` key-value extraction, `parse_chunk()` handling payload types (metadata vs media).
- **Dependencies/integration:** Uses bytestream helpers, creates streams lazily, sets parsing mode (`AVSTREAM_PARSE_TIMESTAMPS`), supports codecs like ADX/HCA/H264/VP9 depending on metadata.
- **Risks/study notes:** Strict chunk-size/offset arithmetic; unsupported codec IDs only logged but may leave unusable streams; channel arrays fixed at `[4][256]`.

## `sources/multimedia/ffmpeg/libavformat/utils.c`
- **Purpose:** Large lavf utility hub: packet I/O helpers, codec-tag mapping, filename templating, URL splitting, network init, query-option parsing, misc data/time helpers.
- **Key symbols/config:** `av_get_packet/av_append_packet`, `ff_alloc_extradata`, `av_url_split`, `ff_parse_opts_from_query_string`, `ff_dict_set_timestamp`, NTP conversion helpers.
- **Dependencies/integration:** Cross-cutting dependency for many demuxers/muxers/protocols; bridges `avio`, `avutil`, `network`, option systems.
- **Risks/study notes:** Option-query parsing has nuanced behavior (bool-without-value, URL-decoding of keys/values); many helpers are foundational and regression-sensitive.

## `sources/multimedia/ffmpeg/libavformat/vag.c`
- **Purpose:** Demuxes Sony PS2 VAG ADPCM audio (mono/stereo layout variants).
- **Key symbols/config:** Header parse logic infers channels/duration/sample_rate and block alignment; packet reads fixed `block_align`.
- **Dependencies/integration:** Single audio stream with `AV_CODEC_ID_ADPCM_PSX`.
- **Risks/study notes:** Duration/channel inference relies on header conventions and secondary `VAGp` probe at `0x1000`; malformed headers can miscompute seek/length behavior.

## `sources/multimedia/ffmpeg/libavformat/vapoursynth.c`
- **Purpose:** Demuxer that executes VapourSynth scripts and exposes generated frames as `WRAPPED_AVFRAME` packets.
- **Key symbols/config:** Dynamic VSScript loading, `VSContext` (`max_script_size`, node/frame state), pixel-format matcher (`match_pixfmt`), frame reference lifetime bridge via `AVBufferRef`.
- **Dependencies/integration:** External VapourSynth runtime + script API, dlopen/dlsym, ffmpeg frame/packet wrapping path.
- **Risks/study notes:** Security-sensitive by nature (executes script code); strict constant-format requirement (non-constant rejected); lifetime management between VS frames and AVFrame buffers is critical.

## `sources/multimedia/ffmpeg/libavformat/vc1dec.c`
- **Purpose:** Raw VC-1 elementary stream probe + demuxer definition.
- **Key symbols/config:** `vc1_probe()` scans start codes and validates advanced profile sequence/entry/frame pattern.
- **Dependencies/integration:** Uses `FF_DEF_RAWVIDEO_DEMUXER2` macro path from `rawdec`.
- **Risks/study notes:** Probe score is heuristic; malformed start-code scanning boundaries are sensitive.

## `sources/multimedia/ffmpeg/libavformat/vc1test.c`
- **Purpose:** Demuxes VC-1 test bitstream (`.rcv`) per SMPTE 421 Annex L.
- **Key symbols/config:** Header/extradata parsing (`VC1_EXTRADATA_SIZE`), fps/timestamp mode handling (`0xFFFFFFFF` => ms time base), packet keyframe flag extraction.
- **Dependencies/integration:** Produces WMV3 video stream, uses generic packet read path.
- **Risks/study notes:** Strong header assumptions; bad size/fps fields produce invalid-data or fallback timing.

## `sources/multimedia/ffmpeg/libavformat/vc1testenc.c`
- **Purpose:** Muxes VC-1 test (`.rcv`) bitstreams, writing fixed header + framed payload records.
- **Key symbols/config:** `RCVContext.frames` backpatch on trailer, header fields for HRD/FPS mode, per-packet size+keyflag+pts output.
- **Dependencies/integration:** FFOutputFormat for single WMV3 video stream.
- **Risks/study notes:** Trailer frame-count rewrite needs seekable output for exact count; assumes 32-bit style packet header packing.

## `sources/multimedia/ffmpeg/libavformat/version.c`
- **Purpose:** Exposes libavformat runtime version/config/license strings.
- **Key symbols/config:** `avformat_version`, `avformat_configuration`, `avformat_license`, `av_format_ffversion`.
- **Dependencies/integration:** Tied to build-time macros (`FFMPEG_VERSION`, `FFMPEG_CONFIGURATION`, `FFMPEG_LICENSE`).
- **Risks/study notes:** Low-risk; mostly ABI/reporting.

## `sources/multimedia/ffmpeg/libavformat/version.h`
- **Purpose:** Defines libavformat minor/micro version macros and identifier strings.
- **Key symbols/config:** `LIBAVFORMAT_VERSION_MINOR`, `MICRO`, `VERSION_INT`, `LIBAVFORMAT_IDENT`.
- **Dependencies/integration:** Included by public/internal version reporting paths.
- **Risks/study notes:** Version bumps impact downstream ABI checks and feature guards.

## `sources/multimedia/ffmpeg/libavformat/version_major.h`
- **Purpose:** Major-version macro and deprecation feature gates (`FF_API_*`).
- **Key symbols/config:** `LIBAVFORMAT_VERSION_MAJOR 62`, API removal toggles (`<63` guards).
- **Dependencies/integration:** Governs compile-time compatibility paths across lavf.
- **Risks/study notes:** Major bump requires staged API deprecation handling; comments note known compatibility-sensitive tickets.

## `sources/multimedia/ffmpeg/libavformat/vividas.c`
- **Purpose:** Demuxes encrypted/obfuscated Vividas VIV container with SB block structure, VP6 video and Vorbis audio extraction.
- **Key symbols/config:** Key derivation/decode (`decode_key`, `recover_key`, `decode_block`), track parsers (`track_header`, `track_index`), SB block loader and packetizer.
- **Dependencies/integration:** Uses varlen parsing helpers, custom in-memory AVIO contexts, creates video/audio streams with parsed extradata.
- **Risks/study notes:** Very format-specific crypto/bit-level logic; many bounds/offset checks and heuristic audio seek offset (“hand-tuned”) indicate fragility.

## `sources/multimedia/ffmpeg/libavformat/vivo.c`
- **Purpose:** Demuxes legacy Vivo streams with custom packet headers and text metadata preamble.
- **Key symbols/config:** `VivoContext` packet header fields, `vivo_get_packet_header`, metadata key parsing (fps, dimensions, sample rate, duration), packet coalescing by sequence/type.
- **Dependencies/integration:** Two-stream output (video + audio), codec selection depends on detected Vivo version.
- **Risks/study notes:** Header parsing tolerates varied metadata but depends on strict packet coding; unknown packet types are fatal.

## `sources/multimedia/ffmpeg/libavformat/voc.c`
- **Purpose:** Shared VOC constants: codec tag mapping and magic bytes.
- **Key symbols/config:** `ff_voc_codec_tags`, `ff_voc_magic`, `ff_voc_codec_tags_list`.
- **Dependencies/integration:** Used by both `vocdec` and `vocenc` plus packet helper.
- **Risks/study notes:** Mapping completeness controls codec recognition and mux acceptance.

## `sources/multimedia/ffmpeg/libavformat/voc.h`
- **Purpose:** VOC shared declarations and block-type enums.
- **Key symbols/config:** `VocDecContext` state, `VocType` enum, `ff_voc_get_packet()` declaration.
- **Dependencies/integration:** Common header for demux/mux/packet helper.
- **Risks/study notes:** Block type coverage drives parser behavior; unknown/mid-stream variants handled in helper.

## `sources/multimedia/ffmpeg/libavformat/voc_packet.c`
- **Purpose:** Core VOC block parser used by demuxer, handling metadata/data block transitions and producing audio packets.
- **Key symbols/config:** `ff_voc_get_packet`, block handlers (`VOICE_DATA`, `EXTENDED`, `NEW_VOICE_DATA`, etc.), dynamic stream parameter setup, codec-tag resolution.
- **Dependencies/integration:** Uses `VocDecContext`, codec tag table, index entries for seek support.
- **Risks/study notes:** Mid-stream codec changes are mostly ignored (warning-only); sample-rate/size validation is essential to avoid bad duration/PTS progression.

## `sources/multimedia/ffmpeg/libavformat/vocdec.c`
- **Purpose:** VOC demuxer wrapper around shared packet parser.
- **Key symbols/config:** `voc_probe`, `voc_read_header` (legacy header check), `voc_read_packet` lazy stream creation, `voc_read_seek` via built index.
- **Dependencies/integration:** Uses `ff_voc_get_packet`, `VocDecContext`, lavf index APIs.
- **Risks/study notes:** Seek depends on index entries built during reads; nonstandard header sizes unsupported.

## `sources/multimedia/ffmpeg/libavformat/vocenc.c`
- **Purpose:** VOC muxer for audio, writes VOC file header and data blocks.
- **Key symbols/config:** `VocEncContext.param_written`, initial block choice (`NEW_VOICE_DATA` vs legacy/extended), continuation blocks, EOF marker in trailer.
- **Dependencies/integration:** Uses codec tags from shared VOC tables.
- **Risks/study notes:** Supports only single audio stream; codec/tag constraints are strict and error out for unsupported combinations.

## `sources/multimedia/ffmpeg/libavformat/vorbiscomment.c`
- **Purpose:** Writes VorbisComment metadata blocks and computes their encoded length.
- **Key symbols/config:** Metadata key conversion table (`ff_vorbiscomment_metadata_conv`), `ff_vorbiscomment_length`, `ff_vorbiscomment_write`, chapter tag emission (`CHAPTERxxx`/`NAME`).
- **Dependencies/integration:** Used by container muxers needing Vorbis-style comments.
- **Risks/study notes:** Enforces 32-bit field length limits and max 1000 chapters; caller must manage metadata normalization upstream.

## `sources/multimedia/ffmpeg/libavformat/vorbiscomment.h`
- **Purpose:** Public internal declarations for VorbisComment writing utilities.
- **Key symbols/config:** length/write API signatures and metadata conversion table export.
- **Dependencies/integration:** Included by muxers producing VorbisComment sections.
- **Risks/study notes:** Correct pre-sizing via `ff_vorbiscomment_length` avoids partial writes/overflow errors.

## `sources/multimedia/ffmpeg/libavformat/vpcc.c`
- **Purpose:** VPx codec configuration (`vpcC`) feature derivation and box writing (primarily VP9 in ISOBMFF contexts).
- **Key symbols/config:** `ff_isom_get_vpcc_features`, profile/level/bitdepth/chroma derivation, optional bitstream parse for missing profile/depth, `ff_isom_write_vpcc`.
- **Dependencies/integration:** Consumes `AVCodecParameters`, pixel format descriptors, bitreader utilities; used by MP4/WebM-related muxing paths.
- **Risks/study notes:** Derived profile/level may be approximate if stream/frame-rate metadata is incomplete; unsupported pixel formats fail hard.

## `sources/multimedia/ffmpeg/libavformat/vpcc.h`
- **Purpose:** Declarations and struct for VP codec config feature extraction/writing.
- **Key symbols/config:** `VPCC` struct fields and two API entry points.
- **Dependencies/integration:** Shared internal header for mux paths requiring `vpcC`.
- **Risks/study notes:** Caller must supply coherent codecpar/bitstream inputs for accurate config.

## `sources/multimedia/ffmpeg/libavformat/vpk.c`
- **Purpose:** Demuxes Sony PS2 VPK ADPCM container.
- **Key symbols/config:** `VPKDemuxContext` block counters/sizes, header parse deriving duration/block layout, special handling for last partial block, block-based seek.
- **Dependencies/integration:** Single `ADPCM_PSX` audio stream with computed block geometry.
- **Risks/study notes:** Duration and last-block math must stay consistent with ADPCM frame semantics; malformed header fields quickly invalidate parsing.

## `sources/multimedia/ffmpeg/libavformat/vplayerdec.c`
- **Purpose:** Demuxes VPlayer subtitle text files into subtitle packets via queued parser.
- **Key symbols/config:** Timestamp probe/parser (`read_ts`), `FFDemuxSubtitlesQueue` integration, line-by-line ingestion and packet queue finalization.
- **Dependencies/integration:** Reuses shared subtitle queue helpers (`ff_subtitles_*`), outputs `AV_CODEC_ID_VPLAYER`.
- **Risks/study notes:** Timestamp format tolerance is limited to specific `hh:mm:ss[.xx]` patterns; malformed lines are effectively ignored unless they parse as timed entries.

