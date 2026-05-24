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
