# Research: sources/multimedia/ffmpeg/libavformat/mxfdec.c

Source group: `group-023565-a949a97b3aaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavformat/mxfdec.c`

**Purpose**
- Implements FFmpeg’s MXF demuxer (`ff_mxf_demuxer`) for parsing SMPTE KLV-based MXF containers into `AVStream`/`AVPacket`.
- Handles MXF structural metadata resolution (MaterialPackage/SourcePackage/Track/Descriptor), essence packet extraction, index-based timestamping/seeking, and some vendor quirks (Avid/Sony/Canopus/Apple metadata).
- Supports encrypted triplets (AES) and optional extraction of EIA-608 from SMPTE 436M ANC payloads.

**Important symbols/configuration**
- Core state:
  - `MXFContext`: global demux state (partitions, metadata sets, index tables, current KLV, run-in, options).
  - `MXFPartition`, `MXFIndexTableSegment`, `MXFIndexTable`, `MXFTrack`, `MXFDescriptor`, `MXFPackage`, `MXFStructuralComponent`.
- Parsing pipeline:
  - `mxf_read_header()` -> scans KLVs, parses partition + metadata, builds streams.
  - `mxf_parse_structural_metadata()` -> resolves strong refs and creates `AVStream`s.
  - `mxf_compute_index_tables()` / `mxf_compute_ptses_fake_index()` -> index/timestamp model.
  - `mxf_read_packet()` -> per-packet KLV extraction, decryption, payload conversion, PTS/DTS assignment.
  - `mxf_read_seek()` -> index-guided seek with fallback byte seek.
- Metadata dispatch:
  - `mxf_metadata_read_table[]`: UL-to-reader map for all supported MXF metadata sets.
- Codec/container mapping:
  - UL tables: `mxf_picture_essence_container_uls`, `mxf_sound_essence_container_uls`, `mxf_data_essence_container_uls`, plus intra-only/pixel/color/channel-ordering tables.
- Runtime option:
  - `eia608_extract` (`AVOption`): convert SMPTE 436M ANC stream to EIA-608 subtitle packets.
- Limits/guards:
  - `MXF_MAX_CHUNK_SIZE` (32 MiB), `RUN_IN_MAX` (65536), extensive overflow/bounds checks in BER length, index math, offsets.

**Dependencies**
- FFmpeg internals:
  - `libavformat` core (`AVFormatContext`, demux hooks, stream creation/seeking).
  - `libavcodec` helpers (`bytestream`, parser flags, codec IDs).
  - `libavutil` utilities (AES, channel layout, timecode, metadata side-data, memory/math helpers).
- MXF-specific shared defs/tables from `mxf.h` and related ff_mxf helpers (`ff_mxf_codec_uls`, color/pixel UL tables, keys/macros).

**Integration role**
- Registered as input format `mxf` with probe/header/packet/seek/close callbacks.
- Bridges raw MXF KLV structures into FFmpeg’s generic demux model:
  - Stream typing and codec assignment.
  - Stream metadata population (UMID/timecode/project/product tags).
  - Packetized essence output with correct timestamps for decoders downstream.

**Risks / fragile areas**
- Heuristic behavior for non-compliant files:
  - OP detection fallback/guessing, invalid KAG correction, missing index segment synthesis.
  - Multiple index tables: only first one used for seeking.
- Complex offset/index math:
  - Many edge checks exist, but malformed partial files can still trigger invaliddata paths or degraded seeking.
- Wrapping ambiguity:
  - `UnknownWrapped` and mixed wrapping on same `BodySID` may reduce timestamp/packetization reliability.
- Encryption path:
  - Requires caller-provided key; wrong key only detected via check vector warning, payload may still be unusable.
- ANC/audio special parsing:
  - EIA-608/CDP and D-10 AES3 parsing are format-specific and strict; unsupported variants are skipped/error.

**Study notes**
- Best way to understand flow:
  1. `mxf_read_header()` partition scan strategy (forward then footer/backward).
  2. `mxf_read_local_tags()` + `mxf_metadata_read_table[]` for metadata ingestion.
  3. `mxf_parse_structural_metadata()` for strong-ref resolution and stream construction.
  4. `mxf_compute_index_tables()` + `mxf_edit_unit_absolute_offset()` for seek/timestamp mapping.
  5. `mxf_read_packet()` for final essence extraction and per-stream timestamp evolution.
- Key conceptual model: MXF demuxing here is “metadata graph resolution first, essence extraction second,” with index tables as the main source of deterministic seeking/timing.

