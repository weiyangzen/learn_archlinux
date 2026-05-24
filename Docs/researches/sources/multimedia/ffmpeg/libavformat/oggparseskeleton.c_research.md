# Research: sources/multimedia/ffmpeg/libavformat/oggparseskeleton.c

Source group: `group-023567-d0be9389aa8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/nutdec.c`
- Purpose: NUT demuxer implementation (`ff_nut_demuxer`): probe, parse headers, read packets, seek, timestamp lookup, and teardown.
- Important symbols/configuration: startcode scanners (`find_any_startcode`, `find_startcode`), varlen/signed readers (`get_str`, `get_s`), checksum-aware packet framing (`get_packetheader`), header decoders (`decode_main_header`, `decode_stream_header`, `decode_info_header`, `decode_syncpoint`), frame decode path (`decode_frame_header`, `decode_frame`), seek/read timestamp (`read_seek`, `nut_read_timestamp`).
- Dependencies: `nut.h` structures/flags (`FrameCode`, `Syncpoint`, `NUT_*`), AVIO varlen/checksum helpers, codec tag tables from RIFF/ISOBMFF/NUT, metadata conversion helpers.
- Integration role: central reader for `.nut`; builds stream/timebase/framecode state from main/stream/info headers and yields `AVPacket`s with side data, keyframe flags, PTS, and index-backed seeking.
- Risks: complex bounds logic around frame codes and index RLE; many corruption paths trigger resync loops; partial trust of some checksums (`FLAG_CHECKSUM` FIXME); subtle PTS reconstruction via `msb_pts_shift`/LSB full conversion.
- Study notes: trace `nut_read_header` then `nut_read_packet`; focus on syncpoint/index interplay and `skip_reserved + checksum` validation pattern.

### `sources/multimedia/ffmpeg/libavformat/nutenc.c`
- Purpose: NUT muxer (`ff_nut_muxer`) writing headers, frames, syncpoints, optional index, and trailer.
- Important symbols/configuration: timebase picker (`choose_timebase`), frame code table builder (`build_frame_code`), elision headers (`build_elision_headers`), packet framing/checksum (`put_packet`), metadata/info writers, side-data serialization (`write_sm_data`), options (`syncpoints`, `write_index`).
- Dependencies: `nut.h` flags/state, AVIO dyn buffers, codec tags, timestamp/index utilities (`ff_nut_add_sp`, `av_add_index_entry`), metadata conversion.
- Integration role: complements `nutdec.c`; encodes FFmpeg packets into NUT frame-code model with compact headers and syncpoint/index structures for seekability.
- Risks: heuristic frame-code selection and header elision assumptions (many `FIXME`s), strict rejection of negative PTS, periodic header rewrites can surprise downstream tools, index/keyframe bookkeeping is intricate.
- Study notes: understand `get_needed_flags` + frame-code scoring loop in `nut_write_packet`; this drives container efficiency and compatibility.

### `sources/multimedia/ffmpeg/libavformat/nuv.c`
- Purpose: NuppelVideo/MythTV demuxer (`ff_nuv_demuxer`) for probing, stream setup, packet extraction, and timestamp-assisted seeking.
- Important symbols/configuration: frame type enum (`V/D/A/R/X`), codec-data bootstrap (`get_codec_data`), packet loop (`nuv_packet`), resync scanner (`nuv_resync`), timestamp reader (`nuv_read_dts`).
- Dependencies: RIFF/BMP/WAV codec tag mapping, image size validation, channel layout helpers, generic index/timestamp APIs.
- Integration role: ingests legacy NUV/MythTV captures into standard AVStream/AVPacket with per-packet PTS from 12-byte frame headers.
- Risks: weak format guarantees; many packets are skipped silently on unknown subtype; resync relies on literal `"RTjjjj..."` marker and may fail on malformed files.
- Study notes: MythTV extension (`NUV_MYTHEXT`) carries most definitive codec/audio params; defaults are seeded before extension parsing.

### `sources/multimedia/ffmpeg/libavformat/oggdec.c`
- Purpose: core Ogg demux framework (`ff_ogg_demuxer`) shared by codec-specific Ogg parsers.
- Important symbols/configuration: codec registry `ogg_codecs[]`, page reader/CRC verifier (`ogg_read_page`), packet assembler across lacing (`ogg_packet`), save/restore/reset state (`ogg_save`, `ogg_restore`, `ogg_reset`), length estimation (`ogg_get_length`), seek/timestamp (`ogg_read_seek`, `ogg_read_timestamp`).
- Dependencies: `oggdec.h` ABI for per-codec handlers, AVIO seekback/checksum, stream index/search helpers.
- Integration role: orchestrates per-serial stream tracking, chained-stream replacement, packet boundaries, granule-to-PTS flow, and metadata/extradata side-data forwarding.
- Risks: high state complexity (continuations, chained streams, save/restore snapshots); CRC mismatch recovery rewinds and retries; header/data interleaving edge cases can affect `data_offset`.
- Study notes: packetization correctness hinges on `segments[]`, `pstart/psize`, and `incomplete` handling; read those transitions first.

### `sources/multimedia/ffmpeg/libavformat/oggdec.h`
- Purpose: shared Ogg demux interfaces and state structures.
- Important symbols/configuration: `struct ogg_codec` callback contract (`header`, `packet`, `gptopts`, `cleanup`, `nb_header`), `struct ogg_stream` runtime packet/page fields, `struct ogg` global demux context, flags (`OGG_FLAG_CONT/BOS/EOS`), helper inlines (`ogg_find_stream`, `ogg_gptopts`).
- Dependencies: AVFormat types and metadata helpers.
- Integration role: defines plugin-like boundary between `oggdec.c` core and codec parsers (`oggparse*.c`).
- Risks: unsigned `gptopts` return with overflow guard; parser implementations must keep `ogg_stream` invariants consistent.
- Study notes: understanding these structs makes all `oggparse*.c` files much easier; treat as the Ogg demux contract.

### `sources/multimedia/ffmpeg/libavformat/oggenc.c`
- Purpose: Ogg muxer family (`ogg`, `oga`, `ogv`, `spx`, `opus`) with page buffering/sorting and codec-specific header synthesis.
- Important symbols/configuration: page structs (`OGGPage`, `OGGPageList`), mux options (`serial_offset`, `page_duration`, deprecated `pagesize`), header builders (FLAC/Speex/Opus/VP8/Vorbis/Theora), page assembly (`ogg_buffer_data`, `ogg_buffer_page`, `ogg_write_pages`), metadata hot-swap (`ogg_check_new_metadata`).
- Dependencies: Vorbis comment writer, codec extradata/Xiph splitters, CRC, random serial generation, codec-specific granule math.
- Integration role: transforms encoded packets to Ogg pages with proper BOS/EOS, granules, inter-stream ordering, and optional live metadata reinsertion.
- Risks: granule logic is codec-specific and easy to break (Theora/VP8/Opus); metadata reinsertion restarts stream and only supports limited codecs/single-stream safely.
- Study notes: inspect `ogg_write_packet_internal` per codec branch to understand granule semantics and seek correctness.

### `sources/multimedia/ffmpeg/libavformat/oggparsecelt.c`
- Purpose: CELT-over-Ogg parser module (`ff_celt_codec`).
- Important symbols/configuration: `CELT_MAX_EXTRA_HEADERS`, private state `extra_headers_left`, `celt_header` main-header parse (version/sample rate/channels/overlap), extradata packing.
- Dependencies: `oggdec.h` callback model, Vorbis-comment parser for extra headers.
- Integration role: identifies CELT streams, initializes stream params, consumes configured number of extra/comment headers.
- Risks: strict 60-byte main-header expectation; channel/sample-rate trust from header; rejects very high extra-header count.
- Study notes: CELT uses header-only parser path here (no custom `packet` callback).

### `sources/multimedia/ffmpeg/libavformat/oggparsedirac.c`
- Purpose: Dirac-in-Ogg parsers for current and legacy mappings.
- Important symbols/configuration: `dirac_header` via `av_dirac_parse_sequence_header`, granule translators (`dirac_gptopts`, `old_dirac_gptopts`), old magic `"KW-DIRAC"` path.
- Dependencies: libavcodec Dirac header parser, image/SAR validation.
- Integration role: maps granule bitfields to PTS/DTS/keyframe and sets detailed video color/profile fields.
- Risks: documented as “various undocumented things”; signed-granule assumptions and bit unpacking are brittle for nonconforming files.
- Study notes: compare new vs old granule decoding paths; they differ substantially.

### `sources/multimedia/ffmpeg/libavformat/oggparseflac.c`
- Purpose: FLAC-in-Ogg parser (`ff_flac_codec`) plus legacy FLAC mode.
- Important symbols/configuration: FLAC magic/constants, `flac_header` parsing of Ogg FLAC mapping headers + STREAMINFO extraction, `flac_packet` metadata-update handling.
- Dependencies: FLAC streaminfo constants/parser helpers, Vorbis comment metadata update helpers.
- Integration role: initializes FLAC stream parameters/timebase and supports in-stream metadata refresh as packet side data.
- Risks: strict header layout/version checks; old FLAC path depends on parser probing and can fail subtly.
- Study notes: packet callback distinguishes audio frames vs metadata blocks and can emit metadata updates midstream.

### `sources/multimedia/ffmpeg/libavformat/oggparseogm.c`
- Purpose: OGM (Ogg Media) parser variants for video/audio/text and old DirectShow mapping.
- Important symbols/configuration: `ogm_header`, `ogm_dshow_header`, `ogm_packet` (duration/key parsing from OGM packet prefix), codec identification via RIFF tags.
- Dependencies: wav/bmp codec tag maps, Vorbis-comment parser for metadata packets.
- Integration role: enables non-Xiph Ogg content by decoding OGM-specific BOS headers and packet control bytes.
- Risks: OGM header fields are loosely validated; AAC parsing caveat noted; packet duration encoding (`lb`) needs bounds checks.
- Study notes: OGM uses extra per-packet prefix not present in Vorbis/Theora/Opus; `ogm_packet` adjusts `pstart/psize`.

### `sources/multimedia/ffmpeg/libavformat/oggparseopus.c`
- Purpose: Opus-in-Ogg parser (`ff_opus_codec`) with pre-skip/trimming and duration logic.
- Important symbols/configuration: private state (`need_comments`, `pre_skip`, `cur_dts`), header parse (`OpusHead`), comments (`OpusTags`), frame duration decoder (`opus_duration`), EOS end-trimming.
- Dependencies: Vorbis comment helpers, Ogg stream state/granule fields.
- Integration role: sets fixed 48 kHz timing, initial padding/seek preroll, computes packet durations and sample trimming for gapless output.
- Risks: duration parser must interpret TOC correctly; huge granule guard; channel count change explicitly unsupported.
- Study notes: first-page back-calculation of starting DTS is key to correct timeline.

### `sources/multimedia/ffmpeg/libavformat/oggparseskeleton.c`
- Purpose: Ogg Skeleton parser (`ff_skeleton_codec`) for timeline/stream linkage metadata.
- Important symbols/configuration: parses `fishead` (version/start time) and `fisbone` (target serial/start granule), writes skeleton stream as `AVMEDIA_TYPE_DATA`.
- Dependencies: core Ogg stream lookup by serial.
- Integration role: enriches other streams with start granule and avoids incorrect zero-based assumptions.
- Risks: tolerates unknown versions with warnings; duplicate/unknown fisbone serials are non-fatal but reduce accuracy.
- Study notes: this parser mostly influences start-time alignment rather than payload decoding.

### `sources/multimedia/ffmpeg/libavformat/oggparsespeex.c`
- Purpose: Speex-in-Ogg parser (`ff_speex_codec`).
- Important symbols/configuration: `speex_params` state (`packet_size`, `final_packet_duration`, `seq`), header parse with sample-rate/channel validation, packet duration calculation including final EOS correction.
- Dependencies: channel layout defaults, Vorbis comments.
- Integration role: configures Speex stream and derives `pduration` for packet timing from frames-per-packet and page structure.
- Risks: strict mono/stereo enforcement; malformed header fields can overflow without checks (guarded here); EOS duration logic depends on page segmentation.
- Study notes: `ogg_page_packets()` and final-page correction are critical for accurate last packet duration.

### `sources/multimedia/ffmpeg/libavformat/oggparsetheora.c`
- Purpose: Theora-in-Ogg parser (`ff_theora_codec`) including granule math.
- Important symbols/configuration: private `TheoraParams` (`gpshift/gpmask/version`), `theora_header` bit parsing, keyframe/dts mapping (`theora_gptopts`), first-page timestamp bootstrap (`theora_packet`).
- Dependencies: bitreader, Vorbis comment parsing, parser flags.
- Integration role: sets video geometry/timebase/SAR and converts Theora granule positions to packet timestamps/keyframe flags.
- Risks: version-specific bit offsets; invalid timebase fallback to 25 fps; granule interpretation differences pre/post 3.2.1.
- Study notes: understand `gpshift` and `gpmask`; they define iframe/pframe split.

### `sources/multimedia/ffmpeg/libavformat/oggparsevorbis.c`
- Purpose: Vorbis parser (`ff_vorbis_codec`) plus reusable Vorbis-comment parsing/update APIs.
- Important symbols/configuration: metadata parsers (`ff_vorbis_comment`, `ff_vorbis_stream_comment`, `ff_vorbis_update_metadata`), private parser state (`oggvorbis_private`), header reconstruction (`fixup_vorbis_headers`), packet duration and EOS trimming logic.
- Dependencies: Vorbis frame parser (`av_vorbis_parse_*`), replaygain export, FLAC picture parsing from base64 comment blocks.
- Integration role: central metadata and timing engine for Vorbis streams, including dynamic metadata/extradata side-data updates.
- Risks: complex mutable state and midstream header/comment/setup replacement; temporary buffer mutation requirements in comment parser; malformed comments can truncate parsing.
- Study notes: separate three concerns: header assembly, metadata lifecycle, duration/trim computation.

### `sources/multimedia/ffmpeg/libavformat/oggparsevp8.c`
- Purpose: VP8-in-Ogg parser (`ff_vp8_codec`).
- Important symbols/configuration: OggVP8 header parser (`vp8_header` types 0x01/0x02), granule decoder (`vp8_gptopts`), packet duration inference from visible-frame bit.
- Dependencies: Vorbis comment parser for optional VP8 metadata packet.
- Integration role: maps OggVP8 granule fields to PTS/DTS/keyframe and initializes stream dimensions/SAR/timebase.
- Risks: strict header version/type validation; invisible-frame granule correction (`invcnt`) is subtle and easy to regress.
- Study notes: verify how muxer’s VP8 granule packing in `oggenc.c` mirrors this decoder.

### `sources/multimedia/ffmpeg/libavformat/oma.c`
- Purpose: shared OMA constants/tables (sample-rate table and codec tag mappings).
- Important symbols/configuration: `ff_oma_srate_tab`, `ff_oma_codec_tags`, `ff_oma_codec_tags_list`.
- Dependencies: codec-id/tag infrastructure.
- Integration role: single mapping source used by OMA demuxer/muxer.
- Risks: sample-rate table is sparse (terminates with 0); callers must validate lookups.
- Study notes: ATRAC/OMA codec-tag interoperability is centralized here.

### `sources/multimedia/ffmpeg/libavformat/oma.h`
- Purpose: OMA shared definitions and constants.
- Important symbols/configuration: EA3 header sizes/magic, codec ID enum (`OMA_CODECID_*`), external declarations for tables/tags.
- Dependencies: channel layout, internal format helpers.
- Integration role: common contract between `omadec.c` and `omaenc.c`.
- Risks: codec enum includes values unsupported by current muxer/demuxer paths (e.g., WMA id exists but not handled in shown code).
- Study notes: use with `oma.c` to decode header bitfields correctly.

### `sources/multimedia/ffmpeg/libavformat/omadec.c`
- Purpose: Sony OpenMG/OMA demuxer (`ff_oma_demuxer`) including optional DRM decryption and packet timestamping.
- Important symbols/configuration: `OMAContext` crypto/session fields, EA3/ID3 parsing in `oma_read_header`, decrypt path (`decrypt_init`, `kset`, `rprobe`, `nprobe`), packet readers (`read_packet`, `aal_read_packet`), seek IV fixup (`oma_read_seek`).
- Dependencies: ID3v2 metadata/chapter parser, DES crypto API, PCM seek helper, OMA tables from `oma.c/h`.
- Integration role: initializes one audio stream from EA3 header, chooses packetizer by codec variant, decrypts content when keys allow.
- Risks: DRM logic is fragile and key-dependent; many hard-coded offsets in GEOB encryption block parsing; partial reads mark packets corrupt; several codecs unsupported.
- Study notes: separate container parse vs DRM path; `read_packet` function pointer switches between normal and ATRAC Advanced Lossless block mode.

### `sources/multimedia/ffmpeg/libavformat/omaenc.c`
- Purpose: OMA muxer (`ff_oma_muxer`) writing EA3+ID3 wrapper and raw packet payload.
- Important symbols/configuration: `oma_write_header` validates sample rate/codec/extradata, writes ID3v2.3 (`ea3`) + EA3 header fields, supports ATRAC3/ATRAC3+ only.
- Dependencies: ID3v2 writer, raw packet writer (`ff_raw_write_packet`), OMA tables/tags.
- Integration role: emits minimal non-encrypted OMA files with codec parameters encoded into EA3 header bitfields.
- Risks: limited codec coverage; strict extradata size assumptions for ATRAC3 (14 or 10 bytes); no timestamps (`AVFMT_NOTIMESTAMPS`).
- Study notes: good mirror to `omadec.c` header decoding; useful for verifying bitfield meanings.

