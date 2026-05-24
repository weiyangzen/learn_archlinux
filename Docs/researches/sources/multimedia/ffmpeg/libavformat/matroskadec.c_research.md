# Research: sources/multimedia/ffmpeg/libavformat/matroskadec.c

Source group: `group-023560-5ecb846a8f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavformat/matroskadec.c`

**Purpose**
Implements FFmpeg’s Matroska/WebM demuxer: probes EBML headers, parses segment metadata/tracks/chapters/tags/cues, reads clusters and blocks into `AVPacket`s, supports seeking/indexing, and optionally exposes WebM DASH manifest metadata.

**Important symbols and configuration**
- Core context/state:
  - `MatroskaDemuxContext`: global demux state (EBML stack, parsed lists, seek/index state, packet queue, live/DASH flags).
  - `MatroskaTrack`, `MatroskaCluster`, `MatroskaBlock`: per-track and per-block parsing/runtime state.
- EBML framework:
  - `EbmlSyntax` tables (`ebml_syntax`, `matroska_segment`, `matroska_track*`, `matroska_cluster_parsing`, etc.) define ID→type→destination mapping.
  - `ebml_parse()`, `ebml_parse_nest()`, `ebml_read_*()` implement recursive typed parsing with bounds/EOF checks.
  - `ebml_free()` recursively frees parsed trees.
- Demux entrypoints:
  - `matroska_probe`, `matroska_read_header`, `matroska_read_packet`, `matroska_read_seek`, `matroska_read_close`.
  - Registered as `ff_matroska_demuxer`; optional `ff_webm_dash_manifest_demuxer` behind `CONFIG_WEBM_DASH_MANIFEST_DEMUXER`.
- Build-time codec/compression paths:
  - `CONFIG_ZLIB`, `CONFIG_BZLIB` gates content-encoding decompression support.
- Behavior constants:
  - `EBML_UNKNOWN_LENGTH`, `SKIP_THRESHOLD`, `UNKNOWN_EQUIV`, `NEEDS_CHECKING`, `LEVEL_ENDED`.

**Dependencies**
- FFmpeg libs: `libavformat` internals (`demux.h`, `internal.h`, `isom.h`, `oggdec.h`), `libavcodec` helpers/tables, `libavutil` metadata/side-data/math/memory utilities.
- Optional external libs: zlib/bzlib for track compression decoding.
- Container mapping tables: Matroska IDs/tags in `matroska.h`, codec tag resolution via RIFF/MOV tag tables.

**Integration role**
- Converts Matroska EBML structures into FFmpeg-native stream model:
  - `AVStream` creation and `AVCodecParameters` population.
  - Packet side data generation for stereo3D, mastering display metadata, HDR10+/SMPTE2094, spherical projection, cropping, block-additional payloads.
  - Metadata/tag/chapter/attachment mapping into stream/container dictionaries.
  - Cue parsing and `av_add_index_entry` integration for seek/index behavior.
- Handles codec-specific quirks (AAC/ALAC/FLAC/RealAudio/WavPack/ProRes/WebVTT/QuickTime/VFW payload forms).

**Risks and edge cases**
- Very high complexity in recursive syntax-table parsing plus many codec/container special cases; regression-prone.
- Unknown-length EBML and non-seekable resync heuristics can trade off robustness vs false invalid-data detection.
- Mixed strict/non-strict compliance paths may produce different outcomes on malformed files.
- Many dynamic allocations and side-data attachments; memory/error-path correctness is critical.
- Track content encoding handling supports limited combined encodings; unsupported forms are degraded/disabled.

**Study notes**
- Best reading order:
  1. `MatroskaDemuxContext` and major structs.
  2. `EbmlSyntax` tables to understand schema-driven parsing.
  3. `ebml_parse*` and `matroska_resync` for parser control flow and recovery.
  4. `matroska_read_header` + `matroska_parse_tracks` for stream construction.
  5. `matroska_parse_cluster/block/frame` for packetization path.
  6. `matroska_read_seek` + cues/seekhead helpers for random access logic.
- Keep a map of “container field → AV* output field/side-data” while reviewing; most subtle bugs appear in those mappings.

