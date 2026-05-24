# Research: sources/multimedia/ffmpeg/libavformat/mkvtimestamp_v2.c

Source group: `group-023561-41cf3dd168cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/matroskaenc.c`
- **Purpose**: Full Matroska/WebM muxer implementation (`ff_matroska_muxer`, `ff_webm_muxer`, `ff_matroska_audio_muxer`) covering header/tracks/tags/chapters/attachments/clusters/cues/trailer rewrite.
- **Important symbols/config**:
  - Core state: `MatroskaMuxContext`, per-stream `mkv_track`, cue/index structs.
  - EBML writing layer: low-level `put_ebml_*`, master helpers, and in-memory tree writer `EbmlWriter`.
  - Mode flags: `MODE_MATROSKAv2`, `MODE_WEBM`, `IS_WEBM`, `IS_SEEKABLE`.
  - Options table: `reserve_index_space`, `cues_to_front`, `dash`, `live`, `write_crc32`, `default_mode`, `allow_raw_vfw`, etc.
- **Dependencies**:
  - Heavy use of `libavutil` (dict, crc, metadata structs, math), `libavcodec` codec-specific helpers (AV1/AVC/HEVC/VVC, Opus tables, MPEG4Audio parsing, HDR metadata transforms), and `libavformat` internal mux helpers.
- **Integration role**:
  - Receives packets via `mkv_write_flush_packet`/`mkv_write_packet`, clusters packets, may reformat payload (`track->reformat`), writes seekhead/cues and rewrites deferred metadata on trailer for seekable outputs.
  - Handles codecprivate assembly for many codecs and late extradata updates (`AV_PKT_DATA_NEW_EXTRADATA`).
- **Risks**:
  - Complex seek-back logic (info/tracks/tags/cues rewrite) is sensitive to non-seekable/live paths.
  - Multiple size-reservation and EBML length edge cases (`ENOSPC`, `ERANGE`, one-byte-void impossibility handling).
  - Codec-specific branches (AAC/FLAC/AV1/new extradata, blockadditional HDR metadata) are regression-prone.
- **Study notes**:
  - Read flow in order: `mkv_init` → `mkv_write_header` → `mkv_write_packet*` → `mkv_write_trailer`.
  - Track how `track->codecpriv_offset`, `duration_offset`, `blockadditionmapping_offset` are reserved then patched.
  - `EbmlWriter` is key to understanding conditional/discarded masters and exact element sizing.

---

### `sources/multimedia/ffmpeg/libavformat/mca.c`
- **Purpose**: MCA audio demuxer (`ff_mca_demuxer`) for ADPCM THP LE payloads.
- **Important symbols/config**:
  - Context: `MCADemuxContext` (`block_count`, `block_size`, `data_start`, `samples_per_block`).
  - Main functions: `probe`, `read_header`, `read_packet`, `read_seek`.
- **Dependencies**:
  - Uses `ffio_read_size`, `AVCodecParameters`, `avpriv_set_pts_info`, dictionary metadata for loop points.
- **Integration role**:
  - Parses MCA header versions (<=4 and 5 handled differently), derives block framing and coefficient extradata, outputs fixed-size interleaved ADPCM packets.
- **Risks**:
  - Version/layout assumptions can fail on malformed headers; several offset recoveries are best-effort.
  - Integer bounds and file-size dependency for old versions are critical.
- **Study notes**:
  - Focus on version split and `coef_offset` math.
  - Loop metadata is exported in microseconds (`loop_start`, `loop_end`).

---

### `sources/multimedia/ffmpeg/libavformat/mccdec.c`
- **Purpose**: MacCaption MCC demuxer (`ff_mcc_demuxer`) producing either extracted EIA-608 subtitles or SMPTE-436M ANC data.
- **Important symbols/config**:
  - `MCCContext` with option `eia608_extract`.
  - Time handling via `TimeTracker`, `MCCTimecode`, `parse_time_code_rate`, rollover-at-24h logic.
  - Alias expansion table (`aliases`) decoding MCC single-char ANC shorthand.
- **Dependencies**:
  - `subtitles` queue helpers, SMPTE-291/436 codec helpers, timecode utilities.
- **Integration role**:
  - Reads text lines, parses timecode + ANC hex/aliases, converts to packetized subtitle/data stream, supports seeking through subtitle queue.
- **Risks**:
  - Parser is permissive in places (logs and continues); malformed lines can silently drop captions.
  - Timecode interpretation depends on `Time Code Rate` and drop-frame handling.
- **Study notes**:
  - Compare behavior with `eia608_extract=1` vs `0` (different codec type/output payload).
  - Merge behavior when successive entries share same timestamp is intentional.

---

### `sources/multimedia/ffmpeg/libavformat/mccenc.c`
- **Purpose**: MCC muxer (`ff_mcc_muxer`) writing MacCaption text files from SMPTE-436M ANC or EIA-608 input.
- **Important symbols/config**:
  - `MCCContext` options: `override_time_code_rate`, `use_u_alias`, `mcc_version`, `creation_program`, `creation_time`.
  - Header template `MCC_HEADER`; format version enum supports v1/v2.
  - `mcc_bytes_to_hex` performs alias-based compression.
- **Dependencies**:
  - SMPTE-436M iterator/decode APIs, timecode APIs, optional bitstream filter `eia608_to_smpte436m`.
- **Integration role**:
  - Validates one-stream input and allowed frame rates, emits MCC textual header/metadata, serializes ANC packets as timestamped hex/aliases.
- **Risks**:
  - Strict format constraints: unsupported rates/version combinations drop or reject packets.
  - Timestamp absence (`AV_NOPTS_VALUE`) leads to skipped output lines.
- **Study notes**:
  - Version 1 disallows field/line extensions used by v2.
  - Bitexact mode requires deterministic `creation_time` override for reproducibility.

---

### `sources/multimedia/ffmpeg/libavformat/md5proto.c`
- **Purpose**: `md5:` output protocol computing MD5 digest over written bytes.
- **Important symbols/config**:
  - `MD5Context` with `AVMD5*`; protocol hooks `md5_open/write/close`.
- **Dependencies**:
  - `libavutil/md5`, URL protocol I/O (`ffurl_open_whitelist`, `ffurl_write`).
- **Integration role**:
  - Acts as sink/wrapper: collects stream data, emits final hex digest either to target URL (`md5:filename`) or stdout (`md5:`).
- **Risks**:
  - Write-only protocol; misuse with read flags fails.
  - Close-path I/O errors may hide successful hashing but failed digest emission.
- **Study notes**:
  - Digest output includes trailing newline; useful for ffmpeg regression checks.

---

### `sources/multimedia/ffmpeg/libavformat/metadata.c`
- **Purpose**: Internal metadata key conversion between container-native and generic names.
- **Important symbols/config**:
  - `ff_metadata_conv`, `ff_metadata_conv_ctx`.
- **Dependencies**:
  - `AVDictionary`, conversion tables of `AVMetadataConv`.
- **Integration role**:
  - Used by muxers/demuxers before writing/after reading metadata (e.g., Matroska tag conversion).
- **Risks**:
  - Linear-table lookup; conflicting mappings can collapse keys.
  - Rebuilds dictionary; callers must not retain stale entry pointers.
- **Study notes**:
  - Uses `AV_DICT_MULTIKEY | AV_DICT_DEDUP` to preserve multi-values while deduplicating exact duplicates.

---

### `sources/multimedia/ffmpeg/libavformat/metadata.h`
- **Purpose**: Internal header for metadata conversion API.
- **Important symbols/config**:
  - `AVMetadataConv { native, generic }` and function declarations.
- **Dependencies**:
  - `avformat.h`, `libavutil/dict.h`.
- **Integration role**:
  - Shared contract for format modules that perform metadata normalization.
- **Risks**:
  - Internal API; external consumers should use public metadata APIs instead.
- **Study notes**:
  - Minimal but central for consistent metadata key translation.

---

### `sources/multimedia/ffmpeg/libavformat/mgsts.c`
- **Purpose**: Demuxer for Metal Gear Solid: The Twin Snakes container (`ff_mgsts_demuxer`).
- **Important symbols/config**:
  - `read_probe`, `read_header`, `read_packet`.
- **Dependencies**:
  - Uses RIFF codec tag mapping (`ff_codec_bmp_tags`), float-to-rational FPS conversion.
- **Integration role**:
  - Parses fixed header, sets one video stream, reads per-chunk payload as frame packets.
- **Risks**:
  - Strict magic/chunk-size assumptions; malformed chunk sizes quickly invalidate stream.
- **Study notes**:
  - Duration and `nb_frames` are both sourced from same header field.

---

### `sources/multimedia/ffmpeg/libavformat/microdvddec.c`
- **Purpose**: MicroDVD subtitle demuxer (`ff_microdvd_demuxer`).
- **Important symbols/config**:
  - `MicroDVDContext` with subtitle queue and optional `subfps` fallback option.
  - Probe and parser helpers (`get_pts`, `get_duration`).
- **Dependencies**:
  - `FFDemuxSubtitlesQueue`, line parsing helpers.
- **Integration role**:
  - Parses `{start}{end}text` events, optional file-provided FPS and `{DEFAULT}{}` style line as extradata.
- **Risks**:
  - Bad lines are skipped with warnings; partial data loss possible.
  - FPS inference priority (file first, option fallback) affects timestamp interpretation.
- **Study notes**:
  - Default timebase is 23.976 fps when no fps metadata/option exists.

---

### `sources/multimedia/ffmpeg/libavformat/microdvdenc.c`
- **Purpose**: MicroDVD subtitle muxer (`ff_microdvd_muxer`).
- **Important symbols/config**:
  - Writes optional style extradata as `{DEFAULT}{}`.
  - `microdvd_write_packet` writes frame-based `{pts}{end}` lines.
- **Dependencies**:
  - Uses stream `avg_frame_rate` for pts info.
- **Integration role**:
  - Converts subtitle packets to MicroDVD text lines; one line per packet.
- **Risks**:
  - Assumes meaningful frame-based pts/duration; bad upstream timing yields wrong frame numbers.
- **Study notes**:
  - Negative duration emits `{}` open-ended second field.

---

### `sources/multimedia/ffmpeg/libavformat/mj2kdec.c`
- **Purpose**: Raw MJPEG 2000 demuxer probe + macro-defined demuxer.
- **Important symbols/config**:
  - `mjpeg2000_probe` scans for JPEG2000 markers and validity ratio.
  - `FF_DEF_RAWVIDEO_DEMUXER2` instantiates demuxer.
- **Dependencies**:
  - Raw video demuxer framework in `rawdec.h`.
- **Integration role**:
  - Lightweight identification layer for `.j2k` raw codestreams.
- **Risks**:
  - Heuristic probe can false-positive/negative on short/noisy buffers.
- **Study notes**:
  - No custom read logic here; macro supplies standard raw video packetization.

---

### `sources/multimedia/ffmpeg/libavformat/mkvtimestamp_v2.c`
- **Purpose**: Muxer writing mkvtoolnix timecode v2 text files (`ff_mkvtimestamp_v2_muxer`).
- **Important symbols/config**:
  - Header line `# timecode format v2`.
  - Writes packet `dts` per line in milliseconds timebase.
- **Dependencies**:
  - Basic mux infrastructure only.
- **Integration role**:
  - Utility exporter for timestamps, typically single-stream workflows.
- **Risks**:
  - Multi-stream unsupported (warns only); downstream consumer may misinterpret mixed lines.
- **Study notes**:
  - PTS info set to `1/1000`, matching text output units.

---

### `sources/multimedia/ffmpeg/libavformat/mlpdec.c`
- **Purpose**: Raw MLP and TrueHD demuxers (`ff_mlp_demuxer`, `ff_truehd_demuxer`).
- **Important symbols/config**:
  - Shared probe engine `mlp_thd_probe(sync)` counts valid frame/subframe chains.
  - `mlp_read_header` delegates to raw audio header and tries to derive sample rate from sync header.
- **Dependencies**:
  - `mlp_parse.h` (`mlp_samplerate`), raw demux helpers.
- **Integration role**:
  - Registers two demuxers differing by sync word; packet reading is partial raw reads.
- **Risks**:
  - Probe depends on enough contiguous frames; short samples may not score.
  - Sample rate detection is best-effort (seekback/read window dependent).
- **Study notes**:
  - Useful example of dual-format demuxing via sync discrimination.

---

### `sources/multimedia/ffmpeg/libavformat/mlvdec.c`
- **Purpose**: Magic Lantern Video (MLV) demuxer (`ff_mlv_demuxer`) with optional multi-file span support.
- **Important symbols/config**:
  - `MlvContext`: array of file handles (`pb[101]`), class flags, indexing state, raw color metadata.
  - Major paths: `scan_file`, `read_header`, `read_packet`, `get_packet_lj92`.
- **Dependencies**:
  - TIFF helpers for LJ92 wrapping, WAV header parser, index helper APIs, AVIO multi-file opening.
- **Integration role**:
  - Scans blocks to build per-stream indexes (video/audio), collects camera/lens/exposure metadata, then serves packets by timestamp/index across primary + sidecar files.
- **Risks**:
  - Unsupported compression flags (`DELTA`, `LZMA`) return `PATCHWELCOME`.
  - Heavy dependence on accurate index blocks; absent indexes fail demuxing.
  - Complex per-block size math; malformed chunks are hazardous.
- **Study notes**:
  - LJ92 raw frames are exposed by constructing synthetic TIFF headers on the fly.
  - Secondary file logic rewrites filename suffixes `00..99` and validates shared GUID.

---

### `sources/multimedia/ffmpeg/libavformat/mm.c`
- **Purpose**: Demuxer for American Laser Games MM format (`ff_mm_demuxer`).
- **Important symbols/config**:
  - Chunk type constants for video modes/audio/palette.
  - Header lengths `MM_HEADER_LEN_*`.
- **Dependencies**:
  - Basic demux/packet helpers.
- **Integration role**:
  - Parses format header, creates video stream and optional mono PCM stream, then dispatches chunked packets by type.
- **Risks**:
  - Uses 16-bit chunk length from preamble; bad lengths can desync parsing.
  - Unknown chunk types are skipped, potentially dropping recoverable data.
- **Study notes**:
  - Video packets include preamble bytes in payload; decoder expects that container framing.

---

### `sources/multimedia/ffmpeg/libavformat/mmf.c`
- **Purpose**: Yamaha SMAF demuxer and muxer (`ff_mmf_demuxer`, `ff_mmf_muxer`).
- **Important symbols/config**:
  - `MMFContext` tracks key chunk offsets and data bounds.
  - Shared sample-rate code map (`mmf_rates`), plus mux-only `mmf_rate_code`.
  - Mux writes `MMMD/CNTI/OPDA/ATR/Atsq/Awa` chunk layout.
- **Dependencies**:
  - ADPCM YAMAHA codec path, raw packet mux helper for payload writes.
- **Integration role**:
  - Demux: parses SMAF chunks to ADPCM stream.
  - Mux: emits SMAF structure, then patches big-endian sizes/tracking commands in trailer.
- **Risks**:
  - Format support is narrow (specific sample rates, limited chunk variants).
  - Stereo muxing marked experimental unless compliance relaxed.
- **Study notes**:
  - `end_tag_be` is critical: sizes are backpatched big-endian unlike AVI helper defaults.
  - Demux skips optional chunks robustly before locating `Awa*` audio data.

---

### `sources/multimedia/ffmpeg/libavformat/mms.c`
- **Purpose**: Shared MMS protocol helpers for ASF-over-MMS handling.
- **Important symbols/config**:
  - `ff_mms_read_header`, `ff_mms_read_data`, `ff_mms_asf_header_parser`.
  - `MMS_MAX_STREAMS` sanity bound.
- **Dependencies**:
  - ASF GUID tables (`asf.h`), low-level memory/byte parsing.
- **Integration role**:
  - Supports MMS transport modules by parsing ASF header objects, discovering streams, packet length, and managing buffered header/data reads.
- **Risks**:
  - Header parser relies on chunk-size correctness; malformed ASF objects can break state.
  - Stream count and output buffer sizing are guarded but still tightly coupled.
- **Study notes**:
  - Special-case chunk sizing for some ASF GUID types reflects MMS/ASF quirks, not generic ASF parsing rules.

---

### `sources/multimedia/ffmpeg/libavformat/mms.h`
- **Purpose**: Internal shared MMS context/ABI for protocol implementations.
- **Important symbols/config**:
  - `MMSContext` buffers, ASF header state, stream list (`MMSStream`).
  - Function declarations for parser/read helpers.
- **Dependencies**:
  - `url.h` and AVIO-facing protocol layers.
- **Integration role**:
  - Central state object used by MMS protocol frontends.
- **Risks**:
  - Fixed buffer sizes (`out_buffer[512]`, `in_buffer[65536]`) require caller discipline.
- **Study notes**:
  - `asf_header_read_size` + `asf_header_size` pairing underpins staged header delivery.

