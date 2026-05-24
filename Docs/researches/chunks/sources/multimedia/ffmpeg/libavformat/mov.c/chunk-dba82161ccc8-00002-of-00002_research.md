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
