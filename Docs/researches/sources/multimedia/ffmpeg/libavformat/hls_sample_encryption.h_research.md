# Research: sources/multimedia/ffmpeg/libavformat/hls_sample_encryption.h

Source group: `group-023555-de4eb13640c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/hls.c`

- **Purpose**
  - FFmpeg **HLS demuxer** (`ff_hls_demuxer`): parses master/media playlists, opens segments, decrypts (AES-128 / SAMPLE-AES), merges packets from multiple playlists/renditions, and exposes unified streams.
- **Important symbols/config**
  - Core structs: `HLSContext`, `playlist`, `variant`, `rendition`, `segment`.
  - Parse flow: `parse_playlist()` handles `#EXT-X-STREAM-INF`, `#EXT-X-KEY`, `#EXT-X-MEDIA`, `#EXT-X-MAP`, `#EXT-X-START`, sequence/duration tags.
  - IO/security: `open_url()` enforces protocol/extension allowlists (`allowed_extensions`, `allowed_segment_extensions`, `extension_picky`), supports HTTP keepalive/multi-request.
  - Live logic: `reload_playlist()`, `select_cur_seq_no()`, hold/reload counters.
  - Data path: `read_data_continuous()` + subdemuxers per playlist; packet arbitration in `hls_read_packet()` by lowest DTS with wrap-aware compare.
  - Seek path: `hls_read_seek()` remaps target timestamp to sequence numbers across playlists.
- **Dependencies**
  - Uses FFmpeg internals: `http`, `id3v2`, nested demuxers, `ff_parse_key_value`, URL/protocol helpers.
  - Uses `hls_sample_encryption.*` for SAMPLE-AES setup parsing/decryption.
- **Integration role**
  - Primary HLS ingestion point in libavformat, bridging network playlists/segments to normal FFmpeg stream APIs (`read_header/read_packet/read_seek`).
- **Risks**
  - Complex state machine across live reload, sequence drift, persistent IO reuse, and multi-playlist sync.
  - Security posture depends on extension/protocol checks; misconfiguration (`ALL`) widens attack surface.
  - Timestamp correctness is subtle for ID3-timestamped elementary audio and PTS wrap.
- **Study notes**
  - Start from `hls_read_header()` and `parse_playlist()` for control flow.
  - Then trace `read_data_continuous()` → subdemuxer `av_read_frame()` → `hls_read_packet()` merge logic.
  - For live/seek bugs, focus on `start_seq_no/cur_seq_no/first_timestamp/cur_timestamp`.

---

## `sources/multimedia/ffmpeg/libavformat/hls_sample_encryption.c`

- **Purpose**
  - Implements **HLS SAMPLE-AES helpers**: parse audio setup metadata and decrypt encrypted audio/video payloads in packets.
- **Important symbols/config**
  - Audio setup: `ff_hls_senc_read_audio_setup_info()`, `ff_hls_senc_parse_audio_setup_info()`.
  - Decryption entry: `ff_hls_senc_decrypt_frame(codec_id, ...)`.
  - Video path: NAL parsing (`get_next_nal_unit`), emulation-byte removal, selective block AES-CBC in `decrypt_nal_unit()`.
  - Audio path: sync-frame scanners for AAC ADTS / AC3 / EAC3, frame payload decryption in `decrypt_sync_frame()`.
- **Dependencies**
  - `libavutil/aes`, codec parser internals (`adts`, `ac3`), channel-layout helpers.
- **Integration role**
  - Called by HLS demuxer when segments use `KEY_SAMPLE_AES`; also parses ID3 private audio-description payload for codec/setup hints.
- **Risks**
  - Manual bitstream/frame parsing is brittle; malformed packets can cause decryption failures.
  - Codec support is narrow (H264, AAC, AC3, EAC3); other codecs return `AVERROR_INVALIDDATA`.
- **Study notes**
  - Verify assumptions against Apple SAMPLE-AES rules (encrypted block pattern, clear/encrypted region offsets).
  - Keep codec-tag mapping synchronized with demuxer comments/call sites.

---

## `sources/multimedia/ffmpeg/libavformat/hls_sample_encryption.h`

- **Purpose**
  - Public internal header for HLS SAMPLE-AES support used by `hls.c`.
- **Important symbols/config**
  - Constants: `HLS_MAX_ID3_TAGS_DATA_LEN`, `HLS_MAX_AUDIO_SETUP_DATA_LEN`.
  - Structs: `HLSCryptoContext` (AES ctx/key/iv), `HLSAudioSetupInfo` (codec tag/id + setup payload).
  - APIs: `ff_hls_senc_read_audio_setup_info`, `ff_hls_senc_parse_audio_setup_info`, `ff_hls_senc_decrypt_frame`.
- **Dependencies**
  - Depends on codec IDs, packets, and `AVStream`/`AV_INPUT_BUFFER_PADDING_SIZE`.
- **Integration role**
  - Contract layer between demuxer and decryption/parser implementation.
- **Risks**
  - Small fixed setup buffer (`10 + padding`) requires careful bounds handling (implemented, but easy to regress).
- **Study notes**
  - Treat this as ABI contract inside libavformat; changing fields/sizes ripples into `hls.c`.

---

## `sources/multimedia/ffmpeg/libavformat/hlsenc.c`

- **Purpose**
  - FFmpeg **HLS muxer/segmenter** (`ff_hls_muxer`): splits output into HLS segments, writes media playlists and optional master playlist, supports TS/fMP4 modes, encryption, variant mapping, and HTTP publishing.
- **Important symbols/config**
  - Core structs: `HLSContext`, `VariantStream`, `HLSSegment`, `ClosedCaptionsStream`.
  - Lifecycle: `hls_init()` → `hls_write_header()` → `hls_write_packet()` segmentation loop → `hls_write_trailer()` finalization.
  - Playlist writing delegated to `hlsplaylist.c` helpers (`ff_hls_write_*`).
  - Key options:
    - segmentation/window: `hls_time`, `hls_init_time`, `hls_list_size`, `hls_segment_size`
    - mode/format: `hls_segment_type` (`mpegts`/`fmp4`), `hls_flags` (`single_file`, `delete_segments`, `append_list`, `program_date_time`, etc.)
    - naming: `hls_segment_filename`, `strftime`, `%v` variant expansion
    - encryption: `hls_key_info_file`, `hls_enc`, `hls_enc_key`, `hls_enc_iv`
    - multi-variant: `var_stream_map`, `cc_stream_map`, `master_pl_name`
    - network: `method`, `http_persistent`, `timeout`, `headers`, `ignore_io_errors`.
- **Dependencies**
  - FFmpeg mux internals, TS/MP4 muxers, HTTP protocol helpers, and playlist writer module.
- **Integration role**
  - Main HLS output backend in libavformat used by `-f hls`.
- **Risks**
  - High branching complexity (single-file vs multi-file, TS vs fMP4, local FS vs HTTP, encryption/no-encryption).
  - Filename-template and `%v` mapping errors are common misconfiguration paths.
  - Some combinations explicitly unsupported/partial (e.g., encrypted fMP4, certain byterange + persistent HTTP cases).
- **Study notes**
  - Debug segmentation timing in `hls_write_packet()` (`start_pts`, `end_pts`, `recording_time`, keyframe split logic).
  - For manifest issues, inspect `hls_window()` and `create_master_playlist()`.
  - For startup mapping issues, inspect `parse_variant_stream_mapstring()` / `parse_cc_stream_mapstring()`.

---

## `sources/multimedia/ffmpeg/libavformat/hlsplaylist.c`

- **Purpose**
  - Shared **playlist text writer** utilities for HLS muxer.
- **Important symbols/config**
  - Header/metadata emitters: `ff_hls_write_playlist_version`, `ff_hls_write_playlist_header`, `ff_hls_write_end_list`.
  - Master playlist entries: `ff_hls_write_audio_rendition`, `ff_hls_write_subtitle_rendition`, `ff_hls_write_stream_info`.
  - Media entries: `ff_hls_write_init_file`, `ff_hls_write_file_entry` (supports discontinuity, byte ranges, PDT, iframe mode).
- **Dependencies**
  - `AVIOContext` output and FFmpeg time utilities (`localtime_r`, timezone formatting fallback).
- **Integration role**
  - Formatting layer called by `hlsenc.c`; centralizes emitted HLS tags.
- **Risks**
  - Manifest compliance and timezone formatting edge cases live here; incorrect output affects player compatibility.
- **Study notes**
  - If validating generated playlist syntax/tags, this file is the canonical writer path.

---

## `sources/multimedia/ffmpeg/libavformat/hlsplaylist.h`

- **Purpose**
  - Header exposing playlist writer API + `PlaylistType` enum to muxer code.
- **Important symbols/config**
  - `PlaylistType` (`NONE`, `EVENT`, `VOD`).
  - Prototypes for all `ff_hls_write_*` helpers.
- **Dependencies**
  - Depends on `AVIOContext`, `AVStream`, core format types.
- **Integration role**
  - Interface boundary between HLS muxing logic (`hlsenc.c`) and text generation (`hlsplaylist.c`).
- **Risks**
  - API signature changes would directly break muxer call sites.
- **Study notes**
  - Useful as quick index of supported playlist-writing features.

---

## `sources/multimedia/ffmpeg/libavformat/hnm.c`

- **Purpose**
  - Demuxer for **Cryo HNM v4/v4A** (`ff_hnm_demuxer`), parsing chunked video stream packets.
- **Important symbols/config**
  - Context: `Hnm4DemuxContext` (`frames`, `currentframe`, `superchunk_remaining`).
  - Probe: checks `HNM4` tag.
  - Header parse: validates resolution range, sets `AV_CODEC_ID_HNM4_VIDEO`, fps timebase (`24`), minimal extradata heuristic (`0x4a` for width 640 else `0x40`).
  - Packet parse: reads superchunks/chunks, emits only PL/IZ/IU chunks as packets; skips SD and unknown chunk IDs.
- **Dependencies**
  - Generic FFmpeg demux APIs; little-endian read helpers.
- **Integration role**
  - Legacy game format input support in libavformat.
- **Risks**
  - Format assumptions are heuristic (v4 vs v4A detection by width); may fail on unusual files.
  - Error recovery on invalid chunk sizes relies on skipping remaining superchunk bytes.
- **Study notes**
  - For decode issues, inspect chunk IDs and frame increment logic (`currentframe` advances on IZ/IU only).

