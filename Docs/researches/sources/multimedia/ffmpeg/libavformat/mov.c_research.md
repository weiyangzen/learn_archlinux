# Research: sources/multimedia/ffmpeg/libavformat/mov.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavformat/mov.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavformat/mov.c/chunk-dba82161ccc8-00001-of-00002_research.md` |
| 2 | 262144-409498 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavformat/mov.c/chunk-dba82161ccc8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dba82161ccc8-00001-of-00002`

## `sources/multimedia/ffmpeg/libavformat/mov.c` (chunk `00001/00002`)

### Purpose
This chunk implements the core of FFmpeg’s MOV/MP4/ISOBMFF demux parsing pipeline: atom readers for container metadata, stream/sample tables, fragmented MP4 indexing, edit-list timeline rewriting, codec extradata extraction, and encryption/DRM metadata handling.

### Important symbols and configuration
- `MOVParseTableEntry`: atom-type → parser dispatch model (central demux extensibility pattern).
- Metadata parsers: `mov_read_udta_string`, `mov_metadata_loci`, `mov_read_covr`, `mov_read_custom`, `mov_read_keys`, `mov_read_ilst`.
- Track/movie headers: `mov_read_mvhd`, `mov_read_mdhd`, `mov_read_tkhd`, `mov_read_hdlr`, `mov_read_trak`.
- Sample table readers: `mov_read_stsd`, `ff_mov_read_stsd_entries`, `mov_read_stco/co64`, `mov_read_stsc`, `mov_read_stsz/stz2`, `mov_read_stts`, `mov_read_ctts`, `mov_read_stss`, `mov_read_stps`.
- Index/timeline builders: `mov_build_index`, `mov_fix_index`, `mov_merge_tts_data`, `build_open_gop_key_points`, `mov_estimate_video_delay`.
- Fragmented MP4 path: `mov_read_moof`, `mov_read_tfhd`, `mov_read_tfdt`, `mov_read_trun`, `mov_read_sidx`, fragment index helpers.
- Encryption/DRM path:
  - CENC plumbing scaffold: `get_current_encryption_info`, `mov_read_sample_encryption_info` (chunk ends mid-function).
  - Audible-specific: `mov_read_adrm`, `mov_aaxc_crypto`, `aax_filter`.
- Feature flags:
  - `CONFIG_ZLIB` gates `cmov` decompression.
  - `CONFIG_IAMFDEC` gates IAMF parsing/stream-group creation (`mov_read_iacb`, `mov_update_iamf_streams`).

### Dependencies
- Heavy reliance on `libavformat` internals (`AVFormatContext`, `AVStream`, `FFStream`, index APIs, chapter APIs).
- `libavutil` for memory, dict, channel layouts, color metadata, rational math, UUID, AES/SHA, bounds-safe arithmetic.
- `libavcodec` for codec IDs/tags, bitstream helpers, codec-specific tables (e.g., AC-3 channel map), IAMF structures, Dolby/HEVC helpers.
- Optional `zlib` for compressed `cmov`.

### Integration role
- This code is the MOV demuxer’s “state mutation core”: it progressively fills `AVStream.codecpar`, stream metadata, packet index entries, side data (color, stereo, mastering display, crop), and track-level IO references.
- It bridges container syntax to decode-ready semantics (codec id normalization, parser requirements, timestamps/DTS/PTS corrections, edit list application, fragment continuity).
- It also enforces practical security/robustness policies (dref origin checks, strict/lenient parsing branches, many malformed-data guards).

### Risks and maintenance hotspots
- High complexity in timestamp/edit-list logic (`mov_fix_index`, CTTS/STTS merge, DTS shift handling) with regression risk for A/V sync and seek behavior.
- Fragment insertion and reindexing (`mov_read_trun`, `fix_frag_index_entries`) are mutation-heavy and sensitive to ordering/overflow bugs.
- Security-sensitive external reference handling (`mov_open_dref`) and DRM key handling deserve careful review for path/origin and key material exposure.
- Many atom readers are tolerant/fallback-based; behavior can differ across strictness modes and malformed files.
- Large surface area for integer overflow/memory pressure despite many checks; fuzzing remains important.

### Study notes
- Next chunk likely contains remaining encryption/CENC atom readers and parser table wiring; review it to complete control-flow mapping.
- For code comprehension, trace lifecycle in this order: `mov_read_moov/trak` → sample table atoms → `mov_build_index`/`mov_fix_index` → fragmented updates (`moof`/`trun`).
- Pay special attention to fields in `MOVStreamContext` (`stts/ctts/tts`, `dts_shift`, `time_offset`, `index_ranges`) since they drive seek/timestamp correctness.

### Chunk 2: `chunk-dba82161ccc8-00002-of-00002`

## `sources/multimedia/ffmpeg/libavformat/mov.c` (CHUNK `chunk-dba82161ccc8-00002-of-00002`)

**Purpose (this chunk)**
- Implements the back half of MOV/MP4 demuxing: encrypted-sample metadata parsing and decryption, HEIF/AVIF item/property parsing, packet read/seek flow, stream-group construction (tiles, timecode refs, LCEVC), cleanup, and demuxer option/registration glue.

**Important symbols and configuration**
- Encryption parsing and state:
  - `mov_read_senc`, `mov_read_saiz`, `mov_read_saio`, `mov_parse_auxiliary_info`
  - `mov_read_schm`, `mov_read_tenc`, `mov_read_pssh`
  - `MOVEncryptionIndex`, `AVEncryptionInfo`, `sc->cenc.*`
- Decryption execution:
  - `cenc_scheme_decrypt`, `cbc1_scheme_decrypt`, `cens_scheme_decrypt`, `cbcs_scheme_decrypt`, `cenc_decrypt`, `cenc_filter`
  - Key lookup via `get_key_from_kid` using `decryption_key` / `decryption_keys`
- HEIF/AVIF path:
  - `mov_read_iloc`, `mov_read_iinf`/`mov_read_infe`, `mov_read_iref*`, `mov_read_iprp`, `mov_read_ispe`/`irot`/`imir`, `mov_read_idat`, `mov_read_pitm`
  - Post-parse assembly: `mov_parse_heif_items`, `mov_parse_tiles`, `read_image_grid`, `read_image_iovl`, `mov_parse_exif_item`
- Core demux flow:
  - `mov_read_default` (atom recursion + dispatch via `mov_default_parse_table`)
  - `mov_read_header`, `mov_read_packet`, `mov_read_seek`, `mov_switch_root`, `mov_find_next_sample`
  - Fragment helpers: `mov_read_mfra`, `read_tfra`, `mov_seek_fragment`
- Registration/options:
  - `mov_options` (e.g. `decryption_key`, `decryption_keys`, `use_mfra_for`, `interleaved_read`, `seek_streams_individually`)
  - `ff_mov_demuxer` hooks (`read_probe/header/packet/seek/close`)

**Dependencies**
- Heavy use of FFmpeg internals: `AVIOContext` I/O, `AVStream`/`AVPacket`/side-data APIs, `ffstream()` index internals, stream-group APIs, atom utilities.
- Crypto/metadata libs: AES CTR/CBC helpers, encryption side-data builders, Exif parser/writer, display matrix utilities, channel layout and ambisonics helpers.
- Relies on many symbols likely defined earlier in file/chunk 1 (`MOVContext`, track/index builders, `sanity_checks`, `mov_build_index`, etc.).

**Integration role**
- This chunk is the operational core connecting parsed atom metadata to runtime packet output:
  - Header parse builds stream state and optional HEIF tile groups.
  - Packet read selects next sample, seeks to data, attaches/updates side data, applies CENC decryption or exports encryption info.
  - Seek logic coordinates per-stream sample position, fragment switching, and timecode/open-key-sample constraints.
  - Close path releases all per-stream/per-fragment/per-item allocations.

**Risks and edge cases**
- Many malformed-input checks exist, but complexity is high around:
  - Encryption metadata consistency (`saiz` without `saio`, sample-count mismatches, EOF mid-aux-info).
  - Fragmented playback state (`frag_index.current`, root switching, partial files).
  - HEIF item references and offsets (idat-relative addressing, non-seekable inputs, tile uniformity assumptions).
- Some features intentionally unsupported (`AVERROR_PATCHWELCOME`) and may fail on valid-but-unhandled files.
- Multiple dynamic allocations in loops (`av_fast_realloc`, per-item arrays) make OOM and cleanup correctness critical.
- Decryption context is cached per stream; key/IV assumptions must match per-sample metadata exactly.

**Study notes**
- Trace CENC end-to-end in this order: `schm/tenc` -> `saiz/saio/senc` -> `MOVEncryptionIndex` population -> `cenc_filter` at packet output.
- For HEIF, trace item graph: `iinf+iloc` creation, `iref` linking, `iprp` property application, then `mov_parse_heif_items` / `mov_parse_tiles`.
- For seek/read behavior, focus on `mov_find_next_sample`, `mov_switch_root`, `mov_seek_stream`, and `mov_finalize_packet` state transitions.
- Keep in mind this is a partial-file view (second chunk), so some setup/data-structure semantics are defined earlier.
