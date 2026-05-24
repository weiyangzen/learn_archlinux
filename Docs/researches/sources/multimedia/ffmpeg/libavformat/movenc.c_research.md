# Research: sources/multimedia/ffmpeg/libavformat/movenc.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavformat/movenc.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavformat/movenc.c/chunk-16a3898e12d1-00001-of-00002_research.md` |
| 2 | 262144-353701 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavformat/movenc.c/chunk-16a3898e12d1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-16a3898e12d1-00001-of-00002`

## `sources/multimedia/ffmpeg/libavformat/movenc.c` (chunk `16a3898e12d1-00001-of-00002`)

### Purpose
Implements the MOV/MP4/3GP/AVIF muxer core for FFmpeg: track setup, sample table generation, codec-specific sample entry boxes, metadata boxes, fragmented MP4 (`moof`/`mdat`) flow, and packet ingestion logic.

### Important symbols and configuration
- `options[]` (`AVOption`): large runtime surface controlling brands, fragmentation, edit lists, encryption, color/gamma, `btrt`, `tmcd`, `prft`, stream-id-to-track-id mapping, etc.
- `mov_isobmff_muxer_class`: binds muxer options into FFmpeg’s option system.
- Central state: `MOVMuxContext`, per-stream `MOVTrack`, per-sample cluster arrays (`track->cluster`), per-fragment info (`track->frag_info`).
- Mode-dependent behavior is pervasive: `MODE_MOV`, `MODE_MP4`, `MODE_AVIF`, `MODE_ISM`, `MODE_PSP`, `MODE_IPOD`, `MODE_3GP`, `MODE_3G2`, `MODE_F4V`.
- Flags (`movflags`) materially alter structure/output: e.g. `FF_MOV_FLAG_FRAGMENT`, `EMPTY_MOOV`, `DELAY_MOOV`, `FASTSTART`, `DEFAULT_BASE_MOOF`, `NEGATIVE_CTS_OFFSETS`, `GLOBAL_SIDX`, `CMAF`, `DASH`.

### Dependencies
- Heavy use of `AVIOContext` write/seek primitives and helper utilities (`ffio_wfourcc`, `update_size`).
- Codec/container helpers from `isom`, `avc`, `hevc`, `vvc`, `vpcc`, `evc`, `lcevc`, `apv`, `dovi_isom`, RTP, TTML, IAMF.
- Metadata/side-data plumbing via libavutil (`AV_PKT_DATA_*` for ICC, mastering display, CLLI, DOVI, stereo3d, spherical, encryption init, etc.).
- Parser dependencies for correctness before writing descriptor atoms (notably AC3/EAC3/TrueHD/VC1 paths).

### Integration role in mux pipeline
- Builds sample tables and track atoms (`stsd`, `stts`, `ctts`, `stsc`, `stsz`, `stco/co64`, `stss`, `sdtp`).
- Writes media descriptions for audio/video/subtitle/hint/tmcd/gpmd with codec-specific child boxes (`avcC`, `hvcC`, `vvcC`, `av1C`, `esds`, `dOps`, `dfLa`, `dec3`, etc.).
- Composes movie-level boxes (`ftyp`, `moov`, `mvhd`, `trak`, `udta/meta`, `mvex`) and fragmented boxes (`moof`, `traf`, `tfhd`, `trun`, `tfdt`, `sidx`, `mfra/tfra`).
- Packet path starts in `ff_mov_write_packet`: validates timestamps, handles extradata evolution (`stsd_count`), converts Annex-B-style payloads to MP4 format, and queues/writes into fragment buffers.
- This chunk ends mid-`ff_mov_write_packet` (AV1 branch), so later write-path details are in the next chunk.

### Risks and edge cases
- Timing correctness risk: DTS/PTS normalization, edit-list math, negative CTS mode, fragment boundary duration estimation.
- Compatibility matrix risk: many mode/flag combinations can produce subtly different atoms; some branches warn about player-specific behavior.
- Extradata dependency risk: several boxes cannot be emitted safely before parsing packets (`delay_moov` often required).
- Large-file/addressing risk: `stco` vs `co64` decisions depend on offsets; incorrect sizing/seeking would corrupt output.
- Fragmented output risk: interleave/separate-moof/global-sidx/trailer options interact in complex ways.
- Metadata risk: writing unofficial boxes depends on `strict_std_compliance`; side-data presence/shape is assumed in several paths.

### Study notes
- Read in this order for comprehension: `ff_mov_write_packet` -> `mov_flush_fragment` -> `mov_write_moov_tag` -> `mov_write_trak_tag` -> `mov_write_stbl_tag`.
- Keep a quick map of atom writers by layer: sample-entry (`stsd` children), media (`mdia/minf/stbl`), track (`tkhd/edts/tref`), movie (`mvhd/moov`), fragment (`moof/traf/trun`), metadata (`udta/meta`).
- Treat `options[]` as the behavior switchboard; most surprising mux output differences come from these flags rather than codec logic alone.

### Chunk 2: `chunk-16a3898e12d1-00002-of-00002`

## `movenc.c` (chunk `00002/00002`) research notes

**Purpose**
- Implements the back half of MOV/MP4-family muxing flow: per-packet write path, fragment decisions, subtitle end-sample handling, track/init validation, trailer finalization, and muxer registrations.
- Covers container variants (`mov`, `mp4`, `3gp`, `3g2`, `psp`, `ipod`, `ismv`, `f4v`, `avif`) plus feature-specific paths (CENC, IAMF, AVIF, RTP hinting, timed ID3/emsg, tmcd, chapters).

**Important symbols / configuration**
- Packet write core:
  - `ff_mov_write_packet()` updates sample tables (`cluster[]`), timestamps (`dts/pts/cts`), keyframe/disposable flags, PRFT side data, `mdat_size`.
  - `mov_write_single_packet()` enforces packet checks, discontinuity/negative CTS handling, fragment flush triggers.
  - `mov_write_packet()` is high-level dispatcher (IAMF assembly, cover image capture, subtitle maintenance, pixel-format special cases).
- Fragmentation and timing flags:
  - `FF_MOV_FLAG_FRAGMENT`, `FRAG_KEYFRAME`, `FRAG_EVERY_FRAME`, `EMPTY_MOOV`, `DELAY_MOOV`, `GLOBAL_SIDX`, `SKIP_SIDX`, `DEFAULT_BASE_MOOF`, `NEGATIVE_CTS_OFFSETS`, `HYBRID_FRAGMENTED`, `FASTSTART`.
- Track lifecycle and metadata helpers:
  - `mov_create_chapter_track()`, `mov_create_timecode_track()`, `enable_tracks()`, `mov_free()`.
  - AVIF finalizer: `avif_write_trailer()` writes `meta`, optional `moov` (animated), then `mdat` and patches extent offsets.
- Initialization and validation:
  - `mov_init()` selects mode by muxer name, derives implicit flags, validates stream groups (LCEVC/IAMF), allocates tracks, enforces codec/container compatibility, sets timescales, initializes CENC.
  - `mov_write_header()` copies extradata, writes identification/mdat scaffolding, optional early `moov`, initializes hint/timecode/chapter tracks.
  - `mov_write_trailer()` closes subtitle intervals, flushes squashed packets/fragments, writes final `moov` or `mfra/sidx`, handles faststart/hybrid rewrite.
- Codec tags and muxer objects:
  - `codec_mp4_tags`, `codec_3gp_tags`, `codec_ism_tags`, `codec_ipod_tags`, `codec_f4v_tags`, `codec_avif_tags`.
  - `FFOutputFormat` definitions: `ff_mov_muxer`, `ff_mp4_muxer`, `ff_ismv_muxer`, etc.

**Dependencies**
- Heavy use of libavformat/libavcodec/libavutil internals:
  - I/O primitives (`avio_*`, `ffio_*`), packet API (`av_packet_*`), stream groups, bitstream filters, logging/error macros.
  - External helpers called here include CENC (`ff_mov_cenc_*`), IAMF (`ff_iamf_*`), subtitle/codec parsers (`mov_parse_*`, `ff_isom_*`), hinting (`ff_mov_init_hinting`, `ff_mov_add_hinted_packet`), and atom writers (`mov_write_moov_tag`, `mov_write_sidx_tags`, `mov_write_mfra_tag`).

**Integration role**
- This chunk is the operational core that turns incoming encoded packets into finalized ISOBMFF outputs:
  - During encode/mux loop: packet normalization, encryption/rewrapping, sample index accumulation, fragment cut decisions.
  - At finalize: computes/patches atom sizes/offsets (`mdat`, `moov`, `sidx`) and performs second-pass relocation (`faststart`, global sidx insertion).
  - Registers all related muxers with shared init/write/free hooks.

**Risks / edge cases**
- Timestamp correctness is fragile: discontinuities, edit-list usage, negative CTS offset policy, and fragmented alignment can produce drift if misconfigured.
- Fragment mode flag combinations have explicit incompatibilities (`hybrid_fragmented` with `faststart`, `frag_interleave` with `omit_tfhd_offset/separate_moof`).
- Non-seekable outputs are rejected in several modes (notably AVIF or when non-fragmented).
- Codec/container gating is strict (e.g., AV1 only MP4/AVIF, VP9 only MP4, VP8 unsupported, TrueHD-in-MP4 experimental compliance gate).
- Encryption path has codec-specific handling; VVC CENC path currently `AVERROR_PATCHWELCOME`.
- AVIF extent offsets must fit 32-bit; failure path returns invalid data.
- Dynamic memory growth for sample clusters and extradata is pervasive; allocation failures are frequent return points.

**Study notes**
- Follow control flow in order: `mov_init` -> `mov_write_header` -> `mov_write_packet/mov_write_single_packet/ff_mov_write_packet` -> `mov_write_trailer`.
- For debugging mux issues, inspect:
  - `track->cluster[]` fields (`dts`, `cts`, `flags`, `size`, `pos`),
  - fragment triggers (`max_fragment_duration/size`, keyframe flags),
  - `use_editlist` + `avoid_negative_ts` interactions.
- For format-specific behavior, compare flag mutations in `mov_init()` by mode (`MODE_ISM`, `MODE_AVIF`, DASH/CMAF flags) and trailer branch logic (fragmented vs non-fragmented).
