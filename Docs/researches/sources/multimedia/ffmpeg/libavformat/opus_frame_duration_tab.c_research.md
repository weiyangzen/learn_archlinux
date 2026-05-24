# Research: sources/multimedia/ffmpeg/libavformat/opus_frame_duration_tab.c

Source group: `group-023568-6fb0790b2662`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/options.c`
- **Purpose:** Core option/class plumbing for `AVFormatContext`, plus constructors for `AVFormatContext`, `AVStream`, and `AVStreamGroup`.
- **Important symbols/config:** `av_format_context_class`, `stream_class`, `stream_group_class`; `io_open_default`/`io_close2_default`; `avformat_new_stream`; `avformat_stream_group_create`; disposition conversion helpers.
- **Dependencies:** `libavutil/opt`, `libavcodec` params/context allocators, IAMF APIs, internal `ff_*` helpers (`ffio_open_whitelist`, `ff_free_stream*`).
- **Integration role:** Central object lifecycle and AVOption exposure point used by most demuxers/muxers through `AVFormatContext` and child classes.
- **Risks/study notes:** Iterator state is bit-packed into pointer bits (`format_child_class_iterate`), so portability assumptions are subtle; stream/group creation has many failure paths and ownership rules worth tracing.

### `sources/multimedia/ffmpeg/libavformat/options_table.h`
- **Purpose:** Defines `avformat_options[]` (public/private AVFormatContext options and defaults).
- **Important symbols/config:** `probesize`, `formatprobesize`, `fflags`, `err_detect`, protocol/codec whitelists, `max_streams`, probe-duration knobs.
- **Dependencies:** `AVOption` API, many `AVFormatContext` fields/macros from `avformat.h` and `internal.h`.
- **Integration role:** Included by `options.c` to bind CLI/API options into `AVFormatContext`’s class.
- **Risks/study notes:** Behavior is highly option-driven; some legacy/deprecated aliases remain (e.g., `f_err_detect`, `f_strict`) and can confuse downstream tooling.

### `sources/multimedia/ffmpeg/libavformat/opus_frame_duration_tab.c`
- **Purpose:** Reuses Opus frame-duration table implementation from codec side.
- **Important symbols/config:** Direct include of `libavcodec/opus/frame_duration_tab.c`.
- **Dependencies:** Build/link coupling to libavcodec internal source file layout.
- **Integration role:** Avoids duplicating duration table logic in libavformat.
- **Risks/study notes:** Include-by-source pattern is fragile to upstream file moves/visibility changes.

### `sources/multimedia/ffmpeg/libavformat/os_support.c`
- **Purpose:** Compatibility shims for networking/OS APIs missing on some targets.
- **Important symbols/config:** Fallback `ff_getaddrinfo`, `ff_getnameinfo`, `ff_gai_strerror`, `ff_socket_nonblock`, and `ff_poll`.
- **Dependencies:** `config.h` feature macros, libc/winsock APIs, `network.h`, `av_malloc`/`av_free`.
- **Integration role:** Uniform OS abstraction layer used by protocol/network code in libavformat.
- **Risks/study notes:** Fallback name resolution is IPv4-centric and limited vs modern `getaddrinfo`; select-based `ff_poll` has FD set limits and platform edge cases.

### `sources/multimedia/ffmpeg/libavformat/os_support.h`
- **Purpose:** Cross-platform macros/types/wrappers for filesystem, sockets, and polling.
- **Important symbols/config:** Windows UTF-8 path wrappers (`win32_*`), `pollfd` fallback definitions, `SHUT_*`, `closesocket`, `is_dos_path`.
- **Dependencies:** heavy compile-time branching via `config.h` feature macros.
- **Integration role:** Header foundation for portable file/network behavior in libavformat.
- **Risks/study notes:** Macro remaps (`stat`, `rename`, `mkdir`, etc.) can surprise callsites; verify behavior when adding new platform code.

### `sources/multimedia/ffmpeg/libavformat/osq.c`
- **Purpose:** Demuxer for raw OSQ audio files.
- **Important symbols/config:** `osq_probe`, `osq_read_header`, `ff_osq_demuxer`, `AV_CODEC_ID_OSQ`.
- **Dependencies:** raw demux helpers (`ff_raw_read_partial_packet`, `ff_get_extradata`), RIFF-like chunk parsing via `avio_*`.
- **Integration role:** Registers as input format `osq` with simple header validation and raw packet reading.
- **Risks/study notes:** Parsing assumes expected chunk order/sizes; malformed chunk loops depend on EOF detection.

### `sources/multimedia/ffmpeg/libavformat/paf.c`
- **Purpose:** Demuxer for Amazing Studio Packed Animation File (PAF) with interleaved video/audio block tables.
- **Important symbols/config:** `PAFDemuxContext`; table readers; `read_header` alloc/init; `read_packet` block reconstruction logic.
- **Dependencies:** `libavcodec/paf.h` constants (`PAF_SOUND_*`), channel layout utils, internal seek/packet helpers.
- **Integration role:** Stateful demuxer reconstructing frame/audio payloads from block indirection tables.
- **Risks/study notes:** Many bounds checks protect against crafted offsets/sizes; memory footprint scales with max block counts.

### `sources/multimedia/ffmpeg/libavformat/pcm.c`
- **Purpose:** Shared PCM demux utilities: packet sizing, packet read, byte-based seek.
- **Important symbols/config:** `ff_pcm_default_packet_size`, `ff_pcm_read_packet`, `ff_pcm_read_seek`, target FPS heuristic (`PCM_DEMUX_TARGET_FPS`).
- **Dependencies:** codec parameter helpers (`av_get_bits_per_sample`), scale/clip math, internal stream/context accessors.
- **Integration role:** Common logic used by multiple raw PCM-family demuxers.
- **Risks/study notes:** Seeks rely on accurate `block_align`/`bit_rate`; bad metadata can produce incorrect positioning.

### `sources/multimedia/ffmpeg/libavformat/pcm.h`
- **Purpose:** Public internal declarations for shared PCM demux helpers.
- **Important symbols/config:** prototypes for `ff_pcm_default_packet_size`, `ff_pcm_read_packet`, `ff_pcm_read_seek`.
- **Dependencies:** `avformat.h`.
- **Integration role:** Interface used by PCM and PVF demuxers.
- **Risks/study notes:** Thin header; semantic guarantees are in `pcm.c`.

### `sources/multimedia/ffmpeg/libavformat/pcmdec.c`
- **Purpose:** Raw PCM demuxer family definitions plus shared header parsing/options.
- **Important symbols/config:** `PCMAudioDemuxerContext`, `pcm_read_header`, macro-generated `ff_pcm_*_demuxer`, `sample_rate`/`ch_layout` AVOptions.
- **Dependencies:** raw codec ID from input format, channel layout API, MIME-type parsing from `pb` options.
- **Integration role:** Registers many PCM variants (and `sln`) using one shared implementation.
- **Risks/study notes:** MIME override path can alter sample rate/channels/endianness dynamically; malformed MIME parameters return invalid-data.

### `sources/multimedia/ffmpeg/libavformat/pcmenc.c`
- **Purpose:** Raw PCM muxer family registration.
- **Important symbols/config:** macro-generated `ff_pcm_*_muxer` entries; `ff_raw_write_packet` as writer.
- **Dependencies:** component config macros and raw mux helper.
- **Integration role:** Provides many output format aliases/extensions for PCM variants.
- **Risks/study notes:** Minimal container logic; timestamps are intentionally absent (`AVFMT_NOTIMESTAMPS`).

### `sources/multimedia/ffmpeg/libavformat/pdvdec.c`
- **Purpose:** Demuxer for Playdate Video (`.pdv`).
- **Important symbols/config:** `PDVDemuxContext`, frame flag/offset tables, index construction, seek via index.
- **Dependencies:** float/int conversion (`av_int2float`), index APIs, `avio` random access.
- **Integration role:** Builds frame index once, then reads packets by frame entry.
- **Risks/study notes:** Validity depends on table consistency; non-seekable or truncated inputs can break packet bounds assumptions.

### `sources/multimedia/ffmpeg/libavformat/pdvenc.c`
- **Purpose:** Muxer for Playdate Video with preallocated offset table and trailer patch-up.
- **Important symbols/config:** `PDVMuxContext`; mandatory `max_frames` option; `PDV_MAX_OFFSET`; `pdv_write_trailer` backpatch logic.
- **Dependencies:** seekable `AVIOContext`, rational-to-intfloat conversion, mux option/class system.
- **Integration role:** Writes placeholder header/table, streams payload, then patches frame count/offset table.
- **Risks/study notes:** Requires seekable output; strict frame/table size limits, and option misconfiguration (`max_frames`) is fatal.

### `sources/multimedia/ffmpeg/libavformat/pjsdec.c`
- **Purpose:** Demuxer for text subtitle format PJS.
- **Important symbols/config:** `read_ts`, line parser, `FFDemuxSubtitlesQueue` usage.
- **Dependencies:** subtitle queue helpers from `subtitles.h`, line reads from `ff_get_line`.
- **Integration role:** Converts text lines to queued subtitle packets with `pts`/duration.
- **Risks/study notes:** Format detection and parsing are permissive but simple; malformed quoting/timestamps are ignored rather than repaired.

### `sources/multimedia/ffmpeg/libavformat/pmpdec.c`
- **Purpose:** Demuxer for PSP PMP container with one video + multiple audio streams.
- **Important symbols/config:** `PMPContext` packet-size table handling; header index scan; packet interleaving logic.
- **Dependencies:** index APIs, fast realloc (`av_fast_malloc`), codec IDs (MPEG4/H264, MP3/AAC).
- **Integration role:** Uses per-frame packet size tables to emit interleaved packets by stream.
- **Risks/study notes:** Audio path assumes packet metadata integrity; AAC is flagged as not fully supported; seek defers to generic behavior.

### `sources/multimedia/ffmpeg/libavformat/pp_bnk.c`
- **Purpose:** Demuxer for Pro Pinball BNK soundbanks with track tables.
- **Important symbols/config:** parsed file/track headers, `PPBnkCtxTrack`, round-robin packet extraction, `is_music` stereo-pair mode.
- **Dependencies:** ADPCM codec ID, channel layout defaults, robust AVIO seek/read.
- **Integration role:** Exposes BNK tracks as one or multiple audio streams; special merge behavior for paired music tracks.
- **Risks/study notes:** Truncation handling is explicit but nuanced; unusual `always1` fields gate unsupported variants (`PATCHWELCOME`).

### `sources/multimedia/ffmpeg/libavformat/prompeg.c`
- **Purpose:** URL protocol implementing Pro-MPEG CoP#3 FEC generation over RTP/UDP.
- **Important symbols/config:** `PrompegContext` (`l`,`d`,`ttl` options), XOR FEC builder, separate row/column FEC sockets.
- **Dependencies:** `url.h`/`ffurl_*` APIs, random seed, RTP packet structure assumptions.
- **Integration role:** Wraps outbound RTP stream and emits FEC packets to `rtp_port+2/+4`.
- **Risks/study notes:** Requires constant RTP packet size and MPEG-TS-over-RTP payload type assumptions; memory/state machine complexity is high.

### `sources/multimedia/ffmpeg/libavformat/protocols.c`
- **Purpose:** Protocol registry utilities (enumeration, class lookup, whitelist/blacklist filtering).
- **Important symbols/config:** `url_protocols` list include, `avio_enum_protocols`, `avio_protocol_get_class`, `ffurl_get_protocols`.
- **Dependencies:** generated `protocol_list.c`, `av_match_name`, `AVClass`.
- **Integration role:** Central discovery/filter layer for all IO protocols.
- **Risks/study notes:** Static registry order influences enumeration; filtering returns heap array caller must manage.

### `sources/multimedia/ffmpeg/libavformat/psxstr.c`
- **Purpose:** Demuxer for PlayStation STR/CD-XA sector streams (with optional RIFF wrapper).
- **Important symbols/config:** sector constants, per-channel `StrChannel` state, probe checks, frame assembly by sector count.
- **Dependencies:** CD sector parsing, packet assembly, ADPCM XA and MDEC codec setup.
- **Integration role:** Dynamically creates audio/video streams per XA channel while scanning sectors.
- **Risks/study notes:** Stateful packet assembly can desync on malformed sector metadata; extensive validation helps but mixed-content streams are tricky.

### `sources/multimedia/ffmpeg/libavformat/pva.c`
- **Purpose:** Demuxer for TechnoTrend PVA transport format.
- **Important symbols/config:** `pva_check`, `read_part_of_packet` (video/audio-specific PTS handling), PES continuation tracking.
- **Dependencies:** MPEG PES helpers (`ff_parse_pes_pts`), index APIs, AVIO scanning.
- **Integration role:** Produces MPEG2 video + MP2 audio packets with PTS extraction and timestamp search support.
- **Risks/study notes:** Recovery logic for malformed audio PES is heuristic; continuation state (`continue_pes`) must stay coherent across seeks/scans.

### `sources/multimedia/ffmpeg/libavformat/pvfdec.c`
- **Purpose:** Demuxer for Portable Voice Format (`PVF1` text header + PCM payload).
- **Important symbols/config:** header parse (`channels/sample_rate/bps`), codec selection via `ff_get_pcm_codec_id`, then shared PCM packet/seek.
- **Dependencies:** `pcm.c` helpers and codec internal API.
- **Integration role:** Lightweight format shim into generic PCM pipeline.
- **Risks/study notes:** Strict sanity checks prevent absurd channel/bps values; assumes payload is raw PCM immediately after header.

### `sources/multimedia/ffmpeg/libavformat/qcp.c`
- **Purpose:** Demuxer for QCP speech container (RIFF-like, GUID-identified codecs).
- **Important symbols/config:** GUID tables for QCELP/EVRC/SMV/4GV; rate-map table parsing; variable-rate `vdat` handling.
- **Dependencies:** RIFF parsing patterns, codec IDs, packet-size selection logic.
- **Integration role:** Reads chunked metadata then emits speech packets using fixed or mode-derived sizes.
- **Risks/study notes:** Unknown GUID hard-fails; malformed mode/rate tables can cause skips or truncated packet behavior.

### `sources/multimedia/ffmpeg/libavformat/qoadec.c`
- **Purpose:** Demuxer for QOA audio.
- **Important symbols/config:** `qoa_probe`, header extraction (`duration/channels/sample_rate`), per-frame packet read using frame header size/duration.
- **Dependencies:** big-endian read helpers, `ffio_ensure_seekback`.
- **Integration role:** Minimal parser that forwards framed QOA payloads with packet durations.
- **Risks/study notes:** Assumes frame headers are trustworthy; short reads at EOF map to end-of-stream quickly.

### `sources/multimedia/ffmpeg/libavformat/qtpalette.c`
- **Purpose:** QuickTime palette extraction and default palette generation.
- **Important symbols/config:** large default palette tables (2/4/16/256), `ff_get_qtpalette`.
- **Dependencies:** AVIO reads in sample description layout, codec ID checks (Cinepak exception).
- **Integration role:** Utility used by MOV/QuickTime decoders needing palette setup for palettized formats.
- **Risks/study notes:** Relies on caller positioning at exact sample-description offset; palette path differs for grayscale/default/embedded table cases.

### `sources/multimedia/ffmpeg/libavformat/qtpalette.h`
- **Purpose:** Declaration for QuickTime palette utility API.
- **Important symbols/config:** `ff_get_qtpalette(int codec_id, AVIOContext *pb, uint32_t *palette)`.
- **Dependencies:** `avio.h`, fixed-width types.
- **Integration role:** Shared interface for demuxers/parsers that decode QuickTime sample descriptions.
- **Risks/study notes:** Caller contract (file offset at sample description start) is critical.

### `sources/multimedia/ffmpeg/libavformat/r3d.c`
- **Purpose:** Demuxer for REDCODE R3D atom-based files.
- **Important symbols/config:** `Atom` parser, handlers for `RED1`, `RDVO`, `REDV`, `REDA`, and end atoms (`REOB/REOF/REOS`).
- **Dependencies:** atom/seek parsing, index creation, metadata dict.
- **Integration role:** Parses camera metadata, emits video/audio packets, and optionally builds duration/index from offset tables.
- **Risks/study notes:** Seek implementation appears suspicious (`avio_seek` target uses `video_offsets_count` rather than table entry), worth deep verification.

### `sources/multimedia/ffmpeg/libavformat/rangecoder_dec.c`
- **Purpose:** Reuses range coder implementation from libavcodec.
- **Important symbols/config:** source-include of `libavcodec/rangecoder.c`.
- **Dependencies:** tight coupling with codec-internal C source.
- **Integration role:** Shares entropy-coder code without duplication.
- **Risks/study notes:** Same maintenance fragility as other include-by-source wrappers.

### `sources/multimedia/ffmpeg/libavformat/rawdec.c`
- **Purpose:** Shared raw demux helpers + selected raw demuxer registrations.
- **Important symbols/config:** `ff_raw_read_partial_packet`, generic audio/video/subtitle/data header readers, raw AVOption classes, MJPEG probe.
- **Dependencies:** `rawdec.h`, option API, component config macros.
- **Integration role:** Base implementation used by many raw format demuxers.
- **Risks/study notes:** Packet size defaults/options strongly affect behavior; probe heuristics (e.g., MJPEG) intentionally probabilistic.

### `sources/multimedia/ffmpeg/libavformat/rawdec.h`
- **Purpose:** Raw demux context structs, API declarations, and registration macros.
- **Important symbols/config:** `FFRawVideoDemuxerContext`, `FFRawDemuxerContext`, `FF_DEF_RAWVIDEO_DEMUXER*`, `FF_DEF_RAWSUB_DEMUXER`.
- **Dependencies:** `avformat.h`, `demux.h`, logging.
- **Integration role:** Macro-based boilerplate reduction for many demuxers.
- **Risks/study notes:** Macro registration hides behavior details; incorrect flags/IDs in macro use can silently misconfigure formats.

### `sources/multimedia/ffmpeg/libavformat/rawenc.c`
- **Purpose:** Shared raw mux write path plus many raw muxer registrations.
- **Important symbols/config:** `ff_raw_write_packet`, per-codec `FFOutputFormat` definitions, bitstream checks for H264/HEVC/VVC/OBU.
- **Dependencies:** component config macros, mux internals, bitstream filter attach helpers.
- **Integration role:** Main registry for raw elementary-stream output muxers.
- **Risks/study notes:** Most muxers are thin wrappers (no timestamps, minimal validation); codec-specific check_bitstream hooks are critical for Annex B style outputs.

### `sources/multimedia/ffmpeg/libavformat/rawenc.h`
- **Purpose:** Declaration for shared raw packet writer.
- **Important symbols/config:** `ff_raw_write_packet`.
- **Dependencies:** `avformat.h`.
- **Integration role:** Common include for raw muxer implementations.
- **Risks/study notes:** No policy here; correctness depends on caller/container constraints.

### `sources/multimedia/ffmpeg/libavformat/rawutils.c`
- **Purpose:** Utilities for raw video packet reshaping and palette extraction.
- **Important symbols/config:** `ff_reshuffle_raw_rgb`, `ff_get_packet_palette`, `CONTAINS_PAL` flow.
- **Dependencies:** image/packet APIs, palette side-data API.
- **Integration role:** Supports demuxers/decoders dealing with stride mismatches and in-band palettes.
- **Risks/study notes:** Requires careful ownership swap (`ppkt` replacement) and return-code handling to avoid leaks or missed palettes.

### `sources/multimedia/ffmpeg/libavformat/rawutils.h`
- **Purpose:** Interface and behavioral contract for raw video utility helpers.
- **Important symbols/config:** `CONTAINS_PAL` constant; detailed comments on return semantics.
- **Dependencies:** codec parameters/packet types, `avformat.h`.
- **Integration role:** Shared contract for callers using stride reshuffle + palette retrieval sequence.
- **Risks/study notes:** Call ordering matters (`ff_reshuffle_raw_rgb` then `ff_get_packet_palette`).

### `sources/multimedia/ffmpeg/libavformat/rawvideodec.c`
- **Purpose:** Raw video demuxer with configurable size/pixfmt/framerate and optional per-plane stride/padding handling.
- **Important symbols/config:** `RawVideoDemuxerContext`; `stride` array option; codec-specific packet-size logic (`bitpacked`, `v210`, `v210x`).
- **Dependencies:** `imgutils`, pixel format descriptors, AVOption array support.
- **Integration role:** Generic raw video input backend for multiple pseudo-formats (`rawvideo`, `bitpacked`, `v210`, `v210x`).
- **Risks/study notes:** Stride validation is strict; padding path reads plane-by-plane and can mark packets corrupt on partial reads.

### `sources/multimedia/ffmpeg/libavformat/rcwtdec.c`
- **Purpose:** Demuxer for RCWT closed-caption format.
- **Important symbols/config:** RCWT header/version check, subtitle queue insertion by timestamp clusters, `AV_CODEC_ID_EIA_608`.
- **Dependencies:** subtitle queue framework, endian helpers.
- **Integration role:** Converts RCWT clusters into subtitle packets for standard subtitle read/seek callbacks.
- **Risks/study notes:** Accepts only RCWT version `0.001`; cluster block count directly controls packet read size.

### `sources/multimedia/ffmpeg/libavformat/rcwtenc.c`
- **Purpose:** Muxer for RCWT captions, grouping CC triplets into same-PTS clusters.
- **Important symbols/config:** `RCWTContext` cluster buffer, `RCWT_CLUSTER_MAX_BLOCKS`, valid-CC filtering in `rcwt_write_packet`.
- **Dependencies:** mux internals, endian helpers, EIA-608 packet semantics.
- **Integration role:** Emits RCWT header and clustered payload, flushing on PTS change/size limit/trailer.
- **Risks/study notes:** Packets without PTS are discarded with warning; byte-wise scan skips invalid triplets and can change block alignment vs source.

