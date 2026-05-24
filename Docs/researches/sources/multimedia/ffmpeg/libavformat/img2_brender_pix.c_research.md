# Research: sources/multimedia/ffmpeg/libavformat/img2_brender_pix.c

Source group: `group-023557-b4a83509e68a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/icodec.c`
- **Purpose:** ICO demuxer; parses multi-image Windows `.ico` files into one FFmpeg video stream per embedded image.
- **Important symbols/config:** `IcoDemuxContext`, `IcoImage`; `probe`, `read_header`, `read_packet`; supports embedded BMP-like payload (`codec==40`) and PNG (`PNGSIG`/`AV_CODEC_ID_PNG`).
- **Dependencies:** `avio_*` I/O, `avformat_new_stream`, packet helpers (`av_get_packet`, `av_new_packet`), byte helpers (`bytestream_put_*`, `AV_RL*`, `AV_WL*`), PNG signature constant.
- **Integration role:** Registered as `ff_ico_demuxer`; produces keyframe packets per icon image, stream index maps to icon index.
- **Risks:** Header/palette rewriting is manual for BMP path; malformed size/offset combos can still stress edge logic. Width/height in ICO directory can be zero/implicit and later overridden, so downstream assumptions must be careful.
- **Study notes:** Good example of “container payload normalization” (injecting BMP file header before decode).

## `sources/multimedia/ffmpeg/libavformat/icoenc.c`
- **Purpose:** ICO muxer; writes multi-image `.ico` files from BMP/PNG frames.
- **Important symbols/config:** `IcoMuxContext`, `IcoImage`; `ico_check_attributes` enforces codec/pixel format/dimension constraints (<=256x256); deferred directory writing in trailer.
- **Dependencies:** `avio_*` write/seek APIs, `ffio_fill` for BMP AND-mask, codec/pixfmt enums.
- **Integration role:** `ff_ico_muxer` writes ICO header, placeholders, payloads, then directory entries in `write_trailer`.
- **Risks:** Assumes seekable output; BMP path depends on packet layout including BITMAPFILEHEADER at byte 0. Size arithmetic for mask and payload must stay consistent with ICO readers.
- **Study notes:** Trailer-backfill pattern is typical for formats requiring offsets/sizes before payload is known.

## `sources/multimedia/ffmpeg/libavformat/id3v1.c`
- **Purpose:** ID3v1 metadata reader and genre mapping table.
- **Important symbols/config:** `ff_id3v1_genre_str[0..191]`; `ff_id3v1_read`; `parse_tag`; `get_string` trims trailing spaces and NUL-terminated fields.
- **Dependencies:** `AVDictionary` metadata APIs, seek/size APIs on `AVIOContext`.
- **Integration role:** Called by demuxers to populate common metadata keys (`title`, `artist`, `album`, `date`, `comment`, `track`, `genre`).
- **Risks:** Legacy fixed-width parsing; assumes ISO-8859-ish single-byte text. Only reads if input is seekable and file size >128.
- **Study notes:** Minimal/robust legacy parser; no transcoding beyond direct byte copy.

## `sources/multimedia/ffmpeg/libavformat/id3v1.h`
- **Purpose:** Public/internal interface for ID3v1 parsing.
- **Important symbols/config:** `ID3v1_TAG_SIZE`, `ID3v1_GENRE_MAX`, `ff_id3v1_genre_str`, `ff_id3v1_read`.
- **Dependencies:** `avformat.h`.
- **Integration role:** Shared contract used by ID3v2 code (`TCON` genre number conversion) and demuxers.
- **Risks:** None significant; constants define compatibility boundary.
- **Study notes:** Small header but central for genre code normalization reuse.

## `sources/multimedia/ffmpeg/libavformat/id3v2.c`
- **Purpose:** Full ID3v2 reader/parser (v2.2/2.3/2.4), including text frames and extra metadata (APIC/CHAP/GEOB/PRIV).
- **Important symbols/config:** `ff_id3v2_match`, `ff_id3v2_tag_len`, `id3v2_parse`; metadata conversion tables (`ff_id3v2_34_metadata_conv`, `ff_id3v2_4_metadata_conv`); extra-meta dispatch table `id3v2_extra_meta_funcs`.
- **Dependencies:** zlib (optional compressed frame support), `AVDictionary`, dynamic buffers, Unicode decode helpers, attached-pic/chapter helpers.
- **Integration role:** Central metadata ingestion path for many demuxers; exports parsed side structures via `ID3v2ExtraMeta` linked list and post-processors (`ff_id3v2_parse_apic`, `...chapters`, `...priv`).
- **Risks:** Complex framing logic (unsynchronization, syncsafe-vs-nonsyncsafe ambiguity, compression/encryption flags) can be fragile on malformed tags. Multiple malloc/read paths demand careful cleanup (mostly handled).
- **Study notes:** Key file for understanding FFmpeg metadata normalization strategy and defensive tag parsing.

## `sources/multimedia/ffmpeg/libavformat/id3v2.h`
- **Purpose:** ID3v2 parser/writer shared API and data model.
- **Important symbols/config:** frame flags, encoding enum, `ID3v2EncContext`, `ID3v2ExtraMeta*` unions, read/write/free/parse function declarations.
- **Dependencies:** `metadata.h`, `internal.h`, codec mime mapping types.
- **Integration role:** Contract across demuxers/muxers and `id3v2.c`/`id3v2enc.c`.
- **Risks:** ABI-sensitive struct layout for internal consumers; prefix `id3v2_priv.` is a semantic convention writers/readers both rely on.
- **Study notes:** Good map of supported non-text ID3 frames in FFmpeg.

## `sources/multimedia/ffmpeg/libavformat/id3v2enc.c`
- **Purpose:** ID3v2 writer for metadata, chapters (CTOC/CHAP), APIC, PRIV.
- **Important symbols/config:** `ff_id3v2_start`, `ff_id3v2_write_metadata`, `ff_id3v2_write_apic`, `ff_id3v2_finish`; syncsafe size writer `id3v2_put_size`; v2.3 date split (`TYER`/`TDAT`).
- **Dependencies:** dict iteration/conversion, dynamic AVIO buffers, codec mime/type maps from `id3v2.h`.
- **Integration role:** Reused by muxers needing ID3 headers; `ff_id3v2_write_simple` provides convenience wrapper.
- **Risks:** Encoding and frame-size version differences are easy regression points. `PRIV` escape decoding rejects malformed `\x..`, which is strict but intentional.
- **Study notes:** Demonstrates metadata canonicalization before emission and version-dependent framing.

## `sources/multimedia/ffmpeg/libavformat/idcin.c`
- **Purpose:** Demuxer for Quake II `.cin` cinematic format.
- **Important symbols/config:** `IdcinDemuxContext`; probabilistic `idcin_probe`; fixed FPS `IDCIN_FPS=14`; alternating video/audio chunk model with 787/788 sample alternation for 11025 Hz.
- **Dependencies:** image size validation, stream creation, extradata load (`HUFFMAN_TABLE_SIZE`), palette side-data emission.
- **Integration role:** Provides `AV_CODEC_ID_IDCIN` video + PCM audio streams; seek resets to first packet offset.
- **Risks:** No magic signature, so probe false-positive/false-negative balance is delicate. Palette heuristic (6-bit vs 8-bit) is best-effort.
- **Study notes:** Strong example of demuxing a poorly specified legacy format using sanity checks.

## `sources/multimedia/ffmpeg/libavformat/idroqdec.c`
- **Purpose:** Demuxer for id RoQ files.
- **Important symbols/config:** chunk constants (`RoQ_INFO`, `RoQ_QUAD_CODEBOOK`, `RoQ_QUAD_VQ`, `RoQ_SOUND_*`), `RoQ_MAGIC_NUMBER`; video PTS and audio sample-count tracking.
- **Dependencies:** chunked I/O (`ffio_read_size`, `ffio_limit`), packet assembly combining codebook+VQ for decoder needs.
- **Integration role:** Creates streams lazily on first relevant chunks; maps audio to `AV_CODEC_ID_ROQ_DPCM`, video to `AV_CODEC_ID_ROQ`.
- **Risks:** Assumes expected chunk ordering; malformed chunk sizes or unknown chunk ids hard-fail.
- **Study notes:** Notable design choice: package codebook with following VQ in one packet.

## `sources/multimedia/ffmpeg/libavformat/idroqenc.c`
- **Purpose:** Minimal RoQ muxer header writer plus raw packet passthrough.
- **Important symbols/config:** `roq_write_header` writes magic and fps byte; warns for non-30 fps “vintage compatibility.”
- **Dependencies:** generic raw mux path (`ff_raw_write_packet`).
- **Integration role:** `ff_roq_muxer` delegates most payload handling to raw writer.
- **Risks:** Enforces integer fps <=255; no deeper structural validation of packet sequence.
- **Study notes:** Thin muxer wrapper around codec-produced RoQ chunks.

## `sources/multimedia/ffmpeg/libavformat/iff.c`
- **Purpose:** Large demuxer for multiple IFF family variants (audio/video/ANIM/DSD/DST).
- **Important symbols/config:** `IffDemuxContext`; many chunk IDs (`FORM/FRM8`, `BMHD`, `CMAP`, `BODY`, `PROP`, etc.); `IFF_EXTRA_VIDEO_SIZE` side metadata contract to decoder.
- **Dependencies:** ID3v2 parser integration for DSD `ID3 ` chunks, channel-layout helpers, extradata alloc, bytestream parsing.
- **Integration role:** Central parser for legacy Amiga-style containers and DSDIFF; creates audio/video streams dynamically from chunk graph.
- **Risks:** Very branch-heavy; many format variants and chunk-size arithmetic paths increase malformed-input surface. Unsupported combinations often return `AVERROR_PATCHWELCOME`.
- **Study notes:** Important for understanding FFmpeg’s chunk-driven demux pattern and codec-tag-based downstream signaling.

## `sources/multimedia/ffmpeg/libavformat/ifv.c`
- **Purpose:** Demuxer for IFV CCTV DVR files with separate frame indexes.
- **Important symbols/config:** `IFVContext`; fixed magic probe; `read_index` builds `AVIndexEntry` tables; hardcoded index offsets (`0xf8`, `0x14918`).
- **Dependencies:** timestamp metadata helper (`ff_dict_set_timestamp`), internal `FFStream` index array access.
- **Integration role:** Interleaves packet output by comparing next video/audio index timestamps; supports incremental index extension blocks.
- **Risks:** Heavy reliance on fixed offsets/layout; nonconforming files likely fail or mis-parse. Audio presence heuristic via codec magic is narrow.
- **Study notes:** Good case for “index-first demux” where packet order is derived from tables, not linear scan.

## `sources/multimedia/ffmpeg/libavformat/ilbc.c`
- **Purpose:** Demuxer/muxer for iLBC storage format (`#!iLBC20` / `#!iLBC30` headers).
- **Important symbols/config:** mode headers, `block_align` 38 vs 50, fixed sample rate 8000 Hz and mono.
- **Dependencies:** raw packet read/write helpers and generic mux scaffolding.
- **Integration role:** Very simple framing layer over iLBC payload blocks; optional muxer behind `CONFIG_ILBC_MUXER`.
- **Risks:** Strict header/mode assumptions; truncated block reads become invalid-data errors.
- **Study notes:** Compact reference for fixed-block audio container handling.

## `sources/multimedia/ffmpeg/libavformat/imf.h`
- **Purpose:** Public/internal data structures and APIs for IMF CPL parsing.
- **Important symbols/config:** `FFIMFCPL`, virtual track/resource structs, marker structs, XML helper APIs, CPL parse/free APIs.
- **Dependencies:** libxml2 types (`xmlNodePtr`, `xmlDocPtr`), UUID/timecode/rational utilities.
- **Integration role:** Shared schema for IMF parser (`imf_cpl.c`) and IMF demuxer (`imfdec.c`).
- **Risks:** Memory ownership crosses XML/libav boundaries; callers must use `ff_imf_cpl_free`.
- **Study notes:** Header mirrors CPL conceptual model (composition -> virtual tracks -> resources).

## `sources/multimedia/ffmpeg/libavformat/imf_cpl.c`
- **Purpose:** Parses IMF CompositionPlaylist XML DOM into `FFIMFCPL`.
- **Important symbols/config:** XML readers (`ff_imf_xml_read_*`), sequence handlers (`push_main_image_2d_sequence`, `push_main_audio_sequence`, `push_marker_sequence`), CPL alloc/free.
- **Dependencies:** libxml2 DOM traversal, AVUUID, AVTimecode, dynamic allocation helpers.
- **Integration role:** Converts CPL XML semantics (edit rates, resource lists, markers, track IDs) into runtime structures consumed by IMF demux playback logic.
- **Risks:** Namespace-insensitive name matching may be brittle for unusual CPL variants; partial-error behavior sometimes logs and continues except OOM.
- **Study notes:** Key bridge from XML spec world to timeline/resource runtime model.

## `sources/multimedia/ffmpeg/libavformat/imfdec.c`
- **Purpose:** IMF package demuxer: parses CPL + ASSETMAP(s), opens MXF track resources, and outputs timeline-aligned packets.
- **Important symbols/config:** `IMFContext`, `IMFAssetLocatorMap`, per-track/resource playback contexts, option `assetmaps`, seek handler `imf_seek`.
- **Dependencies:** `imf_cpl.c` APIs, libxml parsing for ASSETMAP, nested `avformat_open_input` per resource (forced `format_whitelist=mxf`), rational/timestamp math.
- **Integration role:** High-level orchestrator turning composition resources into continuous virtual streams with PTS/DTS offsetting and duration clamping at resource boundaries.
- **Risks:** Complex timestamp/rational conversion and per-resource reopen/seek logic; rounding/coherency issues are possible across differing MXF timebases. Assumes one stream per resource file.
- **Study notes:** Most architecture-heavy file in this group; useful for studying playlist-style virtual timeline demuxing.

## `sources/multimedia/ffmpeg/libavformat/img2.c`
- **Purpose:** Filename-extension to image codec mapping utilities.
- **Important symbols/config:** `ff_img_tags` table via `IMG_TAGS` macro, `ff_guess_image2_codec`, compile-time `static_assert` length checks.
- **Dependencies:** `avstring` case-insensitive compare.
- **Integration role:** Shared helper for image2 demux/mux components and probes that infer codec from path.
- **Risks:** Extension-based inference only; ambiguous/incorrect extensions can mislead.
- **Study notes:** Macro-generated map keeps codec/extension list centralized and validated.

## `sources/multimedia/ffmpeg/libavformat/img2.h`
- **Purpose:** Shared declarations for image2 demuxers.
- **Important symbols/config:** `VideoDemuxData` (pattern mode, frame numbering, glob state, framerate, dimensions), `PatternType`, `IdStrMap`, `ff_img_read_header/packet`.
- **Dependencies:** optional `glob.h`, AVOption system.
- **Integration role:** Common private state used by multiple single-image-format demuxers that delegate to generic image2 logic.
- **Risks:** Pattern/glob/start-number semantics are stateful and can be subtle for callers.
- **Study notes:** Defines the reusable core abstraction behind many format-specific image demux wrappers.

## `sources/multimedia/ffmpeg/libavformat/img2_alias_pix.c`
- **Purpose:** Probe wrapper demuxer for Alias/Wavefront PIX using generic image2 read path.
- **Important symbols/config:** `alias_pix_read_probe` validates header fields and simple RLE row structure; sets `raw_codec_id=AV_CODEC_ID_ALIAS_PIX`.
- **Dependencies:** bytestream big-endian readers, shared `ff_img_options`, `ff_img_read_header/packet`.
- **Integration role:** Lightweight format-specific detection plugged into generic image sequence machinery.
- **Risks:** Probe confidence is heuristic; short buffers can produce low-confidence outcomes.
- **Study notes:** Illustrates thin “probe + codec id + generic loader” demuxer pattern.

## `sources/multimedia/ffmpeg/libavformat/img2_brender_pix.c`
- **Purpose:** Probe wrapper demuxer for BRender PIX.
- **Important symbols/config:** `brender_read_probe` checks 16-byte magic and type field (`0x03`/`0x3D`); `raw_codec_id=AV_CODEC_ID_BRENDER_PIX`.
- **Dependencies:** `AV_RB32`, shared image2 demux option/header/packet path.
- **Integration role:** Another minimal adapter over image2 core.
- **Risks:** Rigid magic checks may reject variant files; otherwise low complexity.
- **Study notes:** Good contrast with Alias PIX probe: stricter signature-based detection.

