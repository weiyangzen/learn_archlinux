# Research: sources/multimedia/ffmpeg/libavformat/avformat_internal.h

Source group: `group-023547-38490e124e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/avformat.h`

- **Purpose:** Main public `libavformat` API contract for demuxing, muxing, I/O, probing, metadata, seeking, and container/stream descriptors.
- **Important symbols/configuration:** `AVFormatContext`, `AVStream`, `AVStreamGroup`, `AVProgram`, `AVChapter`, `AVInputFormat`, `AVOutputFormat`; probe constants (`AVPROBE_*`), format flags (`AVFMT_*`), context flags (`AVFMT_FLAG_*`), stream disposition flags (`AV_DISPOSITION_*`), seek flags (`AVSEEK_FLAG_*`), event flags, and large function surface (`avformat_open_input`, `av_read_frame`, `avformat_write_header`, `av_write_frame`, `av_interleaved_write_frame`, `av_write_trailer`, etc.).
- **Dependencies:** Public headers from `libavcodec` (`packet`, `codec_par`, `codec`), `libavutil` (`dict`, `log`, `frame`), and `avio.h`; version headers gated by `HAVE_AV_CONFIG_H`.
- **Integration role:** Stable ABI/API boundary for applications and format modules; defines ownership/lifetime expectations and timestamp/timebase semantics used throughout FFmpeg.
- **Risks:** Easy misuse of ownership (packets, options dicts, custom IO), incorrect timebase conversions, mixing `av_write_frame`/`av_interleaved_write_frame`, direct struct allocation despite ABI notes, and unsafe URL/protocol handling from untrusted input.
- **Study notes:** Treat this as lifecycle reference: open/probe/find-stream-info/read/seek/close for demuxing, and alloc/configure/write-header/write-packets/write-trailer for muxing; stream-group APIs (`TILE_GRID`, `LCEVC`, `TREF`, IAMF) are newer and worth separate deep dive.

## `sources/multimedia/ffmpeg/libavformat/avformat_internal.h`

- **Purpose:** Internal-only generic avformat-layer API/structures; explicitly not for individual muxer/demuxer inclusion.
- **Important symbols/configuration:** `FormatContextInternal` overlay with muxing and demuxing unions; helpers `ff_fc_internal`, `RELATIVE_TS_BASE`, `is_relative`, `ff_wrap_timestamp`; internal wrappers `FFStreamGroup`; cleanup/util funcs (`ff_flush_packet_queue`, `ff_free_stream`, `ff_free_stream_group`, `ff_find_decoder`, `ff_is_intra_only`).
- **Dependencies:** `avformat.h` and private `internal.h`.
- **Integration role:** Bridges public `AVFormatContext`-facing code and internal queue/timestamp/state management.
- **Risks:** Cast-based overlay assumptions are fragile if layout contracts drift; accidental use by format modules violates intended layering.
- **Study notes:** Useful for understanding how libavformat tracks per-context internal state beyond public struct fields.

## `sources/multimedia/ffmpeg/libavformat/avformatres.rc`

- **Purpose:** Windows resource metadata for the `libavformat` DLL.
- **Important symbols/configuration:** `VERSIONINFO`, `FILEVERSION`/`PRODUCTVERSION` from `LIBAVFORMAT_VERSION_*`, product/build strings via `FFMPEG_VERSION`, `CONFIG_THIS_YEAR`, `BUILDSUF`, `SLIBSUF`.
- **Dependencies:** `windows.h`, `libavformat/version.h`, `libavutil/ffversion.h`, `config.h`.
- **Integration role:** Build-time packaging identity and version information on Windows.
- **Risks:** Metadata drift if version/config macros are inconsistent; Windows-only path.
- **Study notes:** No runtime demux/mux behavior impact.

## `sources/multimedia/ffmpeg/libavformat/avi.h`

- **Purpose:** Shared AVI constants and limits for AVI demuxer/muxer code.
- **Important symbols/configuration:** AVI file flags (`AVIF_*`), stream/index flags (`AVISF_VIDEO_PALCHANGES`, `AVIIF_*`), limits (`AVI_MAX_RIFF_SIZE`, `AVI_MAX_STREAM_COUNT`).
- **Dependencies:** None beyond C preprocessor usage.
- **Integration role:** Centralized protocol constants used by `avidec.c` and `avienc.c`.
- **Risks:** Hard limits (stream count, RIFF size threshold) directly shape mux splitting and compatibility.
- **Study notes:** `AVI_MAX_RIFF_SIZE` drives OpenDML/`AVIX` rollover behavior in muxer.

## `sources/multimedia/ffmpeg/libavformat/avidec.c`

- **Purpose:** AVI demuxer implementation: probe, header parse, index loading, packet reading, seeking, metadata extraction, and cleanup.
- **Important symbols/configuration:**  
  - Context/state: `AVIContext`, per-stream `AVIStream`.  
  - Option: `use_odml` (`AVOption`/`demuxer_class`).  
  - Core flow: `avi_probe`, `avi_read_header`, `avi_read_packet`, `avi_read_seek`, `avi_read_close`.  
  - Indexing: `read_odml_index`, `avi_read_idx1`, `avi_load_index`, `clean_index`.  
  - Interleaving heuristics: `guess_ni_flag`, `check_stream_max_drift`, `ni_prepare_read`, runtime NI switch in `avi_read_packet`.  
  - Resync/parser path: `avi_sync`, parser hints via `FFStream.need_parsing`.  
  - Metadata paths: RIFF INFO/Nikon/EXIF extraction (`avi_extract_stream_metadata`, `avi_metadata_creation_time`).
- **Dependencies:** `demux.h`, `internal.h`, `riff.h`, `dv.h`, `isom.h`, codec helpers (`bytestream`, `exif`, `startcode`), plus util modules.
- **Integration role:** Registered as `ff_avi_demuxer`; supplies AVI packets/timestamps/index entries into generic libavformat decode pipeline.
- **Risks:** Complex malformed-file handling surface; ODML recursive index parsing (depth guarded); heuristic interleaving decisions may affect A/V sync behavior; subtitle sub-demux (`GAB2` path) has nuanced buffer ownership/lifetime handling.
- **Study notes:** Good targets for focused reading are `avi_sync` (chunk scanner), `avi_read_header` (chunk grammar), and NI mode transitions; DV-in-AVI is a distinct special-case path.

## `sources/multimedia/ffmpeg/libavformat/avienc.c`

- **Purpose:** AVI muxer implementation including legacy `idx1` and OpenDML indexing, RIFF chunk writing, packet emission, and trailer finalization.
- **Important symbols/configuration:**  
  - State structs: `AVIContext`, `AVIStream`, `AVIIndex`, `AVIIentry`.  
  - Options: `reserve_index_space`, `write_channel_mask`, `flipped_raw_rgb`.  
  - Core flow: `avi_init`, `avi_write_header`, `avi_write_packet`, `avi_write_trailer`, `avi_deinit`.  
  - Index machinery: `avi_add_ientry`, `write_odml_master`, `avi_write_ix`, `avi_write_idx1`, `update_odml_entry`.  
  - RIFF rollover: `avi_start_new_riff` + `AVI_MAX_RIFF_SIZE` checks in `avi_write_packet_internal`.  
  - Data fixes: raw RGB reshuffle, palette change chunks (`xxpc`), H.264 startcode check, `write_skip_frames` for DTS gaps.
- **Dependencies:** mux internals (`mux.h`, `internal.h`, `avio_internal.h`), RIFF/WAV helpers, raw utils, pixel/codec utilities.
- **Integration role:** Registered as `ff_avi_muxer`; translates interleaved packets into AVI/AVIX chunks with compatible headers and indexes.
- **Risks:** Non-seekable outputs cannot backpatch full index/counters; insufficient reserved master-index space can make output not strictly OpenDML-compliant (explicit warning path); only XSUB subtitles supported; large DTS gaps trigger error guard.
- **Study notes:** Understand index strategy first (`idx1` vs OpenDML leaf/master), then header counters/backpatching; long-duration behavior depends heavily on `reserve_index_space` and RIFF rollover.

